"""HTTP clients for external judges.

* Codeforces — official public API (https://codeforces.com/apiHelp). No key needed for
  the read-only methods we use. Be polite: ~1 request / 2 s.
* LeetCode — no official API. Uses the public GraphQL endpoint the website uses; it may
  change without notice, so everything LeetCode-related is treated as experimental.
* Robocontest — no documented API. The adapter uses the same public JSON endpoints the
  robocontest.uz website calls (/api/tasks, /api/attempts?username=); verdict numbers come
  from the site's own frontend enum (ACCEPTED=9, COMPILATION_ERROR=5). It has no public
  rating, so Robocontest never enters the combined rating. Treated as experimental.

Clients never receive user secrets: only public handles.
"""

import time
from dataclasses import dataclass

import httpx

USER_AGENT = "AlgoSet/1.0 (+https://algoset.study)"


class PlatformError(Exception):
    """The platform answered, but the request failed (unknown handle, bad input)."""


class PlatformUnavailable(Exception):
    """Network problem, rate limit or platform outage. Retry later."""


class NotSupported(Exception):
    """The platform does not support this operation."""


@dataclass
class AcceptedSolve:
    problem_id: str          # Codeforces "4A", LeetCode title slug
    solved_at: int           # unix seconds


@dataclass
class Profile:
    handle: str
    rating: int | None = None
    max_rating: int | None = None
    rated_contests: int = 0
    solved_count: int | None = None
    about: str = ""


@dataclass
class CatalogEntry:
    external_id: str
    title: str
    url: str
    rating: int | None = None
    level: str = ""          # "easy" | "medium" | "hard" | ""
    tags: list = None
    solved_count: int = 0


def level_for_rating(rating: int | None) -> str:
    if rating is None:
        return ""
    return "easy" if rating < 1200 else "medium" if rating < 1900 else "hard"


@dataclass
class Contest:
    external_id: str
    name: str
    start_time: int          # unix seconds
    duration_seconds: int
    url: str


class _Http:
    def __init__(self, base_url: str, transport=None, timeout: float = 20.0, headers: dict | None = None):
        self.client = httpx.Client(
            base_url=base_url, transport=transport, timeout=timeout,
            headers={"User-Agent": USER_AGENT, **(headers or {})},
        )

    def _request(self, method: str, url: str, **kw) -> httpx.Response:
        try:
            resp = self.client.request(method, url, **kw)
        except httpx.HTTPError as exc:
            raise PlatformUnavailable(str(exc)) from exc
        if resp.status_code in (429, 502, 503, 504):
            raise PlatformUnavailable(f"HTTP {resp.status_code}")
        return resp


class CodeforcesClient(_Http):
    platform = "codeforces"

    def __init__(self, transport=None, base_url: str = "https://codeforces.com/api/"):
        super().__init__(base_url, transport=transport)

    def call(self, method: str, **params):
        resp = self._request("GET", method, params=params)
        try:
            data = resp.json()
        except ValueError as exc:
            raise PlatformUnavailable(f"Codeforces returned non-JSON (HTTP {resp.status_code})") from exc
        if data.get("status") != "OK":
            comment = data.get("comment", "")
            if "limit exceeded" in comment.lower():
                raise PlatformUnavailable(comment)
            raise PlatformError(comment or f"HTTP {resp.status_code}")
        return data["result"]

    def profile(self, handle: str) -> Profile:
        info = self.call("user.info", handles=handle)[0]
        history = self.call("user.rating", handle=handle)
        return Profile(handle=info["handle"], rating=info.get("rating"), max_rating=info.get("maxRating"),
                       rated_contests=len(history))

    def submissions(self, handle: str, count: int | None = None) -> list[dict]:
        params = {"handle": handle}
        if count:
            params.update({"from": 1, "count": count})
        return self.call("user.status", **params)

    def accepted(self, handle: str, count: int | None = None) -> list[AcceptedSolve]:
        out = []
        for s in self.submissions(handle, count):
            p = s.get("problem", {})
            if s.get("verdict") == "OK" and "contestId" in p:
                out.append(AcceptedSolve(f"{p['contestId']}{p['index']}", s["creationTimeSeconds"]))
        return out

    def has_compile_error_since(self, handle: str, problem_id: str, since: int) -> bool:
        for s in self.submissions(handle, count=20):
            p = s.get("problem", {})
            if (s.get("verdict") == "COMPILATION_ERROR" and f"{p.get('contestId')}{p.get('index')}" == problem_id
                    and s.get("creationTimeSeconds", 0) >= since):
                return True
        return False

    def problemset(self) -> dict[str, dict]:
        """Every problem in the public archive, keyed like "4A": {"name", "rating", "tags"}."""
        result = self.call("problemset.problems", lang="en")
        return {f"{p['contestId']}{p['index']}": p for p in result.get("problems", []) if "contestId" in p}

    def catalog(self) -> list[CatalogEntry]:
        result = self.call("problemset.problems", lang="en")
        solved = {(s.get("contestId"), s.get("index")): s.get("solvedCount", 0)
                  for s in result.get("problemStatistics", [])}
        return [
            CatalogEntry(
                external_id=f"{p['contestId']}{p['index']}", title=p["name"],
                url=f"https://codeforces.com/problemset/problem/{p['contestId']}/{p['index']}",
                rating=p.get("rating"), level=level_for_rating(p.get("rating")), tags=p.get("tags") or [],
                solved_count=solved.get((p["contestId"], p["index"]), 0),
            )
            for p in result.get("problems", []) if "contestId" in p
        ]

    def upcoming_contests(self) -> list[Contest]:
        out = []
        for c in self.call("contest.list", gym="false"):
            if c.get("phase") == "BEFORE" and c.get("startTimeSeconds"):
                out.append(Contest(str(c["id"]), c["name"], c["startTimeSeconds"], c.get("durationSeconds", 0),
                                   f"https://codeforces.com/contests/{c['id']}"))
        return out


class LeetCodeClient(_Http):
    """Experimental: unofficial GraphQL used by leetcode.com itself."""

    platform = "leetcode"

    PROFILE_Q = """query profile($username: String!) {
      matchedUser(username: $username) {
        username
        profile { aboutMe }
        submitStatsGlobal { acSubmissionNum { difficulty count } }
      }
      userContestRanking(username: $username) { rating attendedContestsCount }
    }"""
    RECENT_AC_Q = """query recentAc($username: String!, $limit: Int!) {
      recentAcSubmissionList(username: $username, limit: $limit) { titleSlug timestamp }
    }"""
    CONTESTS_Q = """query { upcomingContests { title titleSlug startTime duration } }"""
    QUESTION_Q = """query question($titleSlug: String!) {
      question(titleSlug: $titleSlug) { questionFrontendId title titleSlug difficulty isPaidOnly }
    }"""

    def __init__(self, transport=None, base_url: str = "https://leetcode.com/"):
        super().__init__(base_url, transport=transport, headers={"Referer": "https://leetcode.com/", "Content-Type": "application/json"})

    def query(self, query: str, variables: dict | None = None) -> dict:
        resp = self._request("POST", "graphql", json={"query": query, "variables": variables or {}})
        if resp.status_code != 200:
            raise PlatformUnavailable(f"LeetCode HTTP {resp.status_code}")
        try:
            data = resp.json()
        except ValueError as exc:
            raise PlatformUnavailable("LeetCode returned non-JSON") from exc
        if data.get("errors") and not data.get("data"):
            raise PlatformError(str(data["errors"])[:200])
        return data.get("data") or {}

    def profile(self, handle: str) -> Profile:
        data = self.query(self.PROFILE_Q, {"username": handle})
        user = data.get("matchedUser")
        if not user:
            raise PlatformError(f"LeetCode user '{handle}' not found")
        ranking = data.get("userContestRanking") or {}
        solved = None
        for row in (user.get("submitStatsGlobal") or {}).get("acSubmissionNum", []):
            if row.get("difficulty") == "All":
                solved = row.get("count")
        rating = ranking.get("rating")
        return Profile(handle=user["username"], rating=round(rating) if rating else None,
                       rated_contests=ranking.get("attendedContestsCount") or 0, solved_count=solved,
                       about=(user.get("profile") or {}).get("aboutMe") or "")

    def accepted(self, handle: str, count: int | None = None) -> list[AcceptedSolve]:
        data = self.query(self.RECENT_AC_Q, {"username": handle, "limit": min(count or 20, 20)})
        return [AcceptedSolve(s["titleSlug"], int(s["timestamp"])) for s in data.get("recentAcSubmissionList") or []]

    def question(self, slug: str) -> dict | None:
        """Public problem metadata, or None when the slug does not exist."""
        data = self.query(self.QUESTION_Q, {"titleSlug": slug})
        return data.get("question")

    def upcoming_contests(self) -> list[Contest]:
        data = self.query(self.CONTESTS_Q)
        return [Contest(c["titleSlug"], c["title"], int(c["startTime"]), int(c.get("duration") or 0),
                        f"https://leetcode.com/contest/{c['titleSlug']}/")
                for c in data.get("upcomingContests") or [] if int(c["startTime"]) > time.time()]


class RobocontestClient(_Http):
    """Experimental: undocumented public JSON API of robocontest.uz (see module docstring)."""

    platform = "robocontest"
    ACCEPTED = 9
    COMPILATION_ERROR = 5
    PAGE_SIZE = 20  # fixed by the server

    def __init__(self, transport=None, base_url: str = "https://robocontest.uz/api/"):
        super().__init__(base_url, transport=transport, headers={"Accept": "application/json"})

    def _json(self, path: str, **params):
        resp = self._request("GET", path, params=params)
        if resp.status_code == 404:
            return None
        if resp.status_code == 422:
            raise PlatformError("Robocontest rejected the request (unknown user?)")
        if resp.status_code != 200:
            raise PlatformUnavailable(f"Robocontest HTTP {resp.status_code}")
        try:
            return resp.json()
        except ValueError as exc:
            raise PlatformUnavailable("Robocontest returned non-JSON") from exc

    @staticmethod
    def _ts(value: str) -> int:
        from datetime import datetime

        return int(datetime.fromisoformat(value.replace("Z", "+00:00")).timestamp())

    def attempts(self, handle: str, pages: int = 1) -> list[dict]:
        """Newest-first attempts of one user (raises PlatformError for an unknown username)."""
        out = []
        for page in range(1, pages + 1):
            data = self._json("attempts", username=handle, page=page) or {}
            out += data.get("data") or []
            if page >= (data.get("meta") or {}).get("last_page", 1):
                break
        return out

    def question(self, number: str) -> dict | None:
        data = self._json(f"tasks/{number}")
        return (data or {}).get("data")

    def tasks_page(self, page: int) -> dict:
        return self._json("tasks", page=page) or {}

    def catalog(self, pause_seconds: float = 1.0, max_pages: int = 500) -> list[CatalogEntry]:
        """Every task in the public list (20 per page), paced so the site is not hammered."""
        out, page, last = [], 1, 1
        while page <= min(last, max_pages):
            data = self.tasks_page(page)
            if not data.get("data"):
                raise PlatformUnavailable(f"Robocontest task list page {page} is empty")
            last = (data.get("meta") or {}).get("last_page", 1)
            for t in data["data"]:
                level = t.get("difficulty")
                out.append(CatalogEntry(
                    external_id=t["number"], title=t["title"], url=f"https://robocontest.uz/tasks/{t['number']}",
                    level=level if level in ("easy", "medium", "hard") else ("hard" if level else ""),
                    tags=[c["name"] for c in t.get("categories") or []], solved_count=t.get("ac") or 0,
                ))
            page += 1
            if page <= last:
                time.sleep(pause_seconds)
        return out

    def profile(self, handle: str) -> Profile:
        attempts = self.attempts(handle)  # 422 -> PlatformError when the user does not exist
        name = attempts[0]["user"]["username"] if attempts else handle
        return Profile(handle=name, rating=None, rated_contests=0, solved_count=None)

    def accepted(self, handle: str, count: int | None = None) -> list[AcceptedSolve]:
        pages = max(1, -(-(count or 200) // self.PAGE_SIZE)) if count else 50
        return [AcceptedSolve(a["task"]["number"], self._ts(a["created_at"]))
                for a in self.attempts(handle, pages) if a.get("status") == self.ACCEPTED]

    def has_compile_error_since(self, handle: str, problem_id: str, since: int) -> bool:
        return any(a.get("status") == self.COMPILATION_ERROR and a["task"]["number"] == problem_id
                   and self._ts(a["created_at"]) >= since for a in self.attempts(handle))

    def upcoming_contests(self) -> list[Contest]:
        raise NotSupported("Robocontest musobaqalar kalendari ochiq API orqali mavjud emas.")


CLIENTS = {"codeforces": CodeforcesClient, "leetcode": LeetCodeClient, "robocontest": RobocontestClient}
_overrides: dict = {}


def get_client(platform: str):
    if platform in _overrides:
        return _overrides[platform]
    return CLIENTS[platform]()


def set_client_override(platform: str, client) -> None:
    """Tests: replace a platform client (None removes the override)."""
    if client is None:
        _overrides.pop(platform, None)
    else:
        _overrides[platform] = client
