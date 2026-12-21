"""Verify every [[external]] problem in content/uz against the platform itself.

* Codeforces: the official API (problemset.problems) must list the problem; title and
  rating are compared with the TOML entry.
* LeetCode: the public GraphQL `question(titleSlug)` must return the slug; title and
  difficulty are compared, and premium-only problems are flagged.
* Robocontest: the site's public JSON API (/api/tasks/<number>) must return the task;
  the title is compared.

Exit status is 1 when any entry is missing or could not be checked, so this can run in CI.
"""

import json
import time
from pathlib import Path

import httpx
from django.conf import settings
from django.core.management.base import BaseCommand, CommandError

from integrations.clients import NotSupported, PlatformError, PlatformUnavailable, get_client
from learning.content import load_problem_files
from learning.management.commands.import_content import EXTERNAL_URLS

OK, MISMATCH, MISSING, UNVERIFIABLE, ERROR = "ok", "mismatch", "missing", "unverifiable", "error"


class Command(BaseCommand):
    help = "Check that every external problem link in content/uz exists on its platform."

    def add_arguments(self, parser):
        parser.add_argument("--platform", choices=["codeforces", "leetcode", "robocontest"])
        parser.add_argument("--http", action="store_true",
                            help="Also GET each problem page (informational: sites may block bots).")
        parser.add_argument("--json", dest="json_path", help="Write the full report to this file.")
        parser.add_argument("--delay", type=float, default=0.4, help="Seconds between LeetCode requests.")

    def handle(self, *args, **opts):
        root = Path(settings.CONTENT_ROOT)
        entries = [e for e in load_problem_files(root) if e["_kind"] == "external"]
        if opts["platform"]:
            entries = [e for e in entries if e["platform"] == opts["platform"]]
        if not entries:
            raise CommandError(f"No [[external]] entries under {root / 'problems'}")

        report = []
        by_platform: dict[str, list[dict]] = {}
        for e in entries:
            by_platform.setdefault(e["platform"], []).append(e)

        for platform, items in by_platform.items():
            checker = getattr(self, f"_check_{platform}", None)
            if checker is None:
                report += [self._row(e, UNVERIFIABLE, "unknown platform") for e in items]
                continue
            report += checker(items, opts)

        if opts["http"]:
            self._http_check(report)

        self._print(report)
        if opts["json_path"]:
            Path(opts["json_path"]).write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
            self.stdout.write(f"Report written to {opts['json_path']}")
        if any(r["status"] in (MISSING, ERROR) for r in report):
            raise CommandError("Some external links are missing or could not be verified (see above).")

    # ------------------------------------------------------------------ platforms
    def _row(self, e, status, note="", **extra):
        build = EXTERNAL_URLS.get(e["platform"])
        url = build(e["id"]) if build else ""
        return {"platform": e["platform"], "id": e["id"], "title": e.get("title", ""), "lesson": e.get("lesson", ""),
                "required": bool(e.get("required")), "url": url, "status": status, "note": note, **extra}

    def _check_codeforces(self, items, opts):
        try:
            problems = get_client("codeforces").problemset()
        except (PlatformError, PlatformUnavailable) as exc:
            return [self._row(e, ERROR, f"Codeforces API: {exc}") for e in items]
        rows = []
        for e in items:
            p = problems.get(e["id"])
            if p is None:
                rows.append(self._row(e, MISSING, "not in problemset.problems"))
                continue
            notes = []
            if p.get("name") != e.get("title"):
                notes.append(f"title on CF: {p.get('name')!r}")
            if e.get("rating") and p.get("rating") != e.get("rating"):
                notes.append(f"rating on CF: {p.get('rating')}")
            rows.append(self._row(e, MISMATCH if notes else OK, "; ".join(notes)))
        return rows

    def _check_leetcode(self, items, opts):
        client = get_client("leetcode")
        rows = []
        for i, e in enumerate(items):
            if i:
                time.sleep(opts["delay"])
            try:
                q = client.question(e["id"])
            except (PlatformError, PlatformUnavailable) as exc:
                rows.append(self._row(e, ERROR, f"LeetCode GraphQL: {exc}"))
                continue
            if not q:
                rows.append(self._row(e, MISSING, "slug not found"))
                continue
            notes = []
            if q.get("title") != e.get("title"):
                notes.append(f"title on LC: {q.get('title')!r}")
            if e.get("difficulty") and q.get("difficulty") != e.get("difficulty"):
                notes.append(f"difficulty on LC: {q.get('difficulty')}")
            if q.get("isPaidOnly"):
                notes.append("premium-only")
            rows.append(self._row(e, MISMATCH if notes else OK, "; ".join(notes)))
        return rows

    def _check_robocontest(self, items, opts):
        client = get_client("robocontest")
        rows = []
        for i, e in enumerate(items):
            if i:
                time.sleep(opts["delay"])
            try:
                task = client.question(e["id"])
            except (PlatformError, PlatformUnavailable) as exc:
                rows.append(self._row(e, ERROR, f"Robocontest API: {exc}"))
                continue
            except NotSupported as exc:
                rows.append(self._row(e, UNVERIFIABLE, str(exc)))
                continue
            if not task:
                rows.append(self._row(e, MISSING, "task number not found"))
                continue
            note = "" if task.get("title") == e.get("title") else f"title on Robocontest: {task.get('title')!r}"
            rows.append(self._row(e, MISMATCH if note else OK, note))
        return rows

    def _http_check(self, report):
        with httpx.Client(timeout=15, follow_redirects=True, headers={"User-Agent": "AlgoSet link checker"}) as client:
            for r in report:
                if not r["url"]:
                    continue
                try:
                    r["http_status"] = client.get(r["url"]).status_code
                except httpx.HTTPError as exc:
                    r["http_status"] = f"error: {type(exc).__name__}"

    # ------------------------------------------------------------------ output
    def _print(self, report):
        for r in report:
            if r["status"] != OK or r.get("http_status") not in (None, 200):
                http = f" [HTTP {r['http_status']}]" if "http_status" in r else ""
                self.stdout.write(f"{r['status'].upper():12} {r['platform']:11} {r['id']:28} {r['note']}{http}")
        totals: dict[str, dict[str, int]] = {}
        for r in report:
            totals.setdefault(r["platform"], {}).setdefault(r["status"], 0)
            totals[r["platform"]][r["status"]] += 1
        for platform, counts in totals.items():
            summary = ", ".join(f"{k}={v}" for k, v in sorted(counts.items()))
            self.stdout.write(self.style.SUCCESS(f"{platform}: {sum(counts.values())} links ({summary})"))
