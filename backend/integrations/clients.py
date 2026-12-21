"""HTTP clients for external judges.

* Codeforces — official public API (https://codeforces.com/apiHelp). No key needed for
  the read-only methods we use. Be polite: ~1 request / 2 s.
* LeetCode — no official API. Uses the public GraphQL endpoint the website uses; it may
  change without notice, so everything LeetCode-related is treated as experimental.
* Robocontest — no public API. Placeholder adapter: linking and verification are not
  supported until the platform offers an API (or an admin verifies manually).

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

    def upcoming_contests(self) -> list[Contest]:
        data = self.query(self.CONTESTS_Q)
        return [Contest(c["titleSlug"], c["title"], int(c["startTime"]), int(c.get("duration") or 0),
                        f"https://leetcode.com/contest/{c['titleSlug']}/")
                for c in data.get("upcomingContests") or [] if int(c["startTime"]) > time.time()]


class RobocontestClient:
    """Placeholder. robocontest.uz has no public API; implement when one is available."""

    platform = "robocontest"

    def __init__(self, transport=None):
        pass

    def _unsupported(self, *args, **kwargs):
        raise NotSupported("Robocontest hozircha ochiq API taqdim etmaydi.")

    profile = accepted = upcoming_contests = _unsupported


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
