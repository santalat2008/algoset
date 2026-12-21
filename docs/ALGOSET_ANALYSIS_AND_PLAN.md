# Algo Set — Codebase Analysis & Development Plan

_Date: 2026-12-21 · Scope: full repository review against the product vision. No code was changed._

---

## 1. Verdict in one paragraph

The repository is a **competent generic "mini-LeetCode" skeleton** (Django REST + Next.js, problem authoring with versions and test cases, contests with Elo, publication workflow, 56 passing tests). But it is **not yet the product you described**. Almost none of the defining features exist: there is **no lesson gating**, **no beginner curriculum worth the name** (15 thin lessons, 6 problems), **no Codeforces / LeetCode / Robocontest integration**, **no contest notifications**, and **no difficulty-based points or cross-platform rating**. On top of that, the code runner is **not safe to expose to the internet**. Effort so far has gone into infrastructure (authoring studio, problem versioning, a 70 KB judge spec) rather than into the thing that makes Algo Set unique: the learning path and its content.

**Recommendation:** keep the stack and most of the backend, but restructure around a new core — `Course → Module → Lesson → LessonProblem` with server-enforced progression — replace the runner with a real sandbox, and treat content as the main product. Do **not** rewrite from scratch.

---

## 2. What exists today

| Area | State |
|---|---|
| Stack | Django 5.0 + DRF + SimpleJWT, PostgreSQL (SQLite fallback), Next.js 14 (App Router, JS, Tailwind), Docker Compose |
| Size | ~10k lines of real code. Backend logic is concentrated in four huge files: `views.py` (1.4k), `services.py` (1.2k), `serializers.py` (1.2k), `tests.py` (1.8k). One Django app, `core`, holds everything. |
| Auth | Registration, email verification, JWT login, 4 roles (student/author/admin/superadmin) |
| Learning | `TopicCategory → Topic → Lesson`, with lessons as raw HTML strings. `curriculum_data.py` contains 3 categories, 13 topics, **15 lessons** |
| Problems | `Problem` + `ProblemVersion` + `TestGroup` / `TestCase`, validation runs, ZIP import, checkers (exact / float / custom) |
| Judge | Python only. Runs `subprocess` inside the web container, with an AST blacklist |
| Contests | Internal contests, +100 per solve, Elo rating calculation by admin |
| Gamification | `xp` (+50 per accepted submission), `level = xp // 500`, streak days |
| Frontend | Home, tutorials, problems, contests, profile, progress, plus a large admin studio (`admin/page.jsx` 2.1k lines, `learning/studio` 1.9k, `contests/studio` 1.8k) |
| Tests | `manage.py test core`: **56 tests, all pass** (~3.5 min, slow because they spawn processes) |

---

## 3. Gap analysis against your vision

| Requirement | Status | Notes |
|---|---|---|
| Zero-to-pro Python, then algorithms | 🟥 **Missing** | 15 lessons. The first "variables" lesson mentions C++/Java typing and IEEE 754, and links to the **Two Sum** problem, which is far too hard for someone on day 1. Most lessons reuse `two-sum` / `reverse-integer` as their "practice". |
| Strict gating (next lesson locked until the lesson and ALL its problems are solved) | 🟥 **Missing** | `LessonViewSet.complete` is a **toggle** that anyone can call on any lesson, with no checks (`backend/core/views.py:604`). Nothing is locked anywhere, on either the backend or the frontend. |
| Problems ordered easy → hard per lesson | 🟥 **Missing** | `Lesson.related_problems` is an unordered M2M with no "required" flag. |
| Thorough, self-contained Uzbek | 🟨 **Weak** | The content exists but is short, written in an "olympiad" tone, and assumes prior knowledge. The tutorial page also contains **hardcoded fallback lesson text** inside the JSX (`frontend/src/app/tutorials/[slug]/page.jsx`). |
| Codeforces / LeetCode / Robocontest problems | 🟥 **Missing** | Zero code. The names appear only in UI text. |
| Contest notifications | 🟥 **Missing** | No notification model, no scheduler, no Telegram or email alerts. |
| Difficulty-based points | 🟥 **Wrong** | A flat +50 XP for **every** accepted submission, **including re-solving the same problem** (`record_user_activity` in `backend/core/services.py:110`). This can be farmed for unlimited points. |
| Combined rating across 3 platforms | 🟥 **Missing** | `User.rating` is internal Elo only. Users have no fields to link external accounts. |

---

## 4. Critical problems (fix before anything goes public)

### 4.1 The code runner is not a sandbox: this is a remote code execution risk
`backend/core/services.py` runs user code with `subprocess.run([sys.executable, "-I", file])` **inside the Django container**, protected only by an AST blacklist. I verified that both of these pass `validate_code_safety`:

```python
import io; io.open("/etc/passwd").read()        # reads any file
getattr(__builtins__, "ev" + "al")               # recovers eval
```

There is also no memory limit, no process limit, and no network isolation. User code runs synchronously inside the HTTP request, so a few slow submissions block the server. Production sets `ENABLE_CODE_EXECUTION=False` by default, which means **the core feature is effectively turned off in prod**. Custom checkers, which are author-written Python, run the same way.

**Fix:** move execution out of the web process into an isolated sandbox. My advice is to **self-host [Judge0](https://github.com/judge0/judge0)** (Docker, uses isolate, 60+ languages, async API) or use a small worker with `nsjail` / `isolate` plus a job queue. The 70 KB `STAGE_C1_ARCHITECTURE_SECURITY_DESIGN.md` (Redis Streams, deficit round-robin, Lua leases, fencing tokens) is **massively over-engineered** for a platform with no users yet. A queue (Celery/RQ + Redis) and Judge0 cover 100% of what you need for the next 1–2 years.

### 4.2 Two parallel sources of truth for tests
Submissions are graded against the legacy JSON fields `Problem.sample_test_cases` / `hidden_test_cases`. The authoring studio writes `TestCase` rows on `ProblemVersion`, and `publish_problem_version` copies them back into the JSON. Grading also ignores the version's `time_limit_ms` (it always uses 2 s, capped at 5 s). Pick one source: the `TestCase` rows of the published version.

### 4.3 Points can be farmed and progress can be faked
- +50 XP on every accepted submission, even repeats.
- Lessons and topics can be "completed" (and un-completed) with a single POST.
- Contest scoring is +100 per problem regardless of difficulty, and there is no penalty for wrong attempts.

### 4.4 Repository hygiene
- `backend/.git/` is a stray, broken nested git directory (it contains only `objects`). Delete it.
- `backend/.venv`, `backend/db.sqlite3`, and `.idea/` sit inside the project. They are ignored by git, which is good, but they clutter the tree.
- `requirements.txt` lists `gunicorn` and `django-filter` twice. Celery/amqp are installed in the venv but not listed.
- `frontend/package.json` is named `algolearn-frontend`, and its `test` script points to a file that does not exist.
- There are two competing seed commands: `seed_algoset` (old slugs) and `import_tutorials` (new slugs). They produce **duplicate, overlapping curricula**. `docker-compose.yml` runs `seed_algoset` on every start.
- Lesson content is stored as raw HTML inside a 1,000-line Python file and rendered with `dangerouslySetInnerHTML`. That makes it hard to write, hard to review, and an XSS risk if sanitization is ever skipped.

---

## 5. Structural problems (why it feels messy)

1. **A single `core` app** holds auth, learning, problems, judge, contests, gamification, and moderation. Every change touches the same 1,000+ line files.
2. **The domain model doesn't match the product.** `TopicCategory → Topic → Lesson` has no notion of an ordered course, prerequisites, or required problems. Gating cannot be bolted on cleanly; it needs its own model.
3. **Bilingual columns everywhere** (`title_uz` / `title_en`, `statement_uz` / `statement_en`, …). The product is Uzbek-first. English doubles authoring work for no current benefit. Either drop English or move it into a translation table later.
4. **The admin studio is ~5,500 lines of hand-built React.** For a team of 1–2 people, Django Admin plus Markdown files in git would be faster to work with and far less code to maintain.
5. **The frontend is plain JS with `fetch` + `useEffect` in each page,** with no data layer, no types, and auth tokens in `localStorage`. This is acceptable for now. Adding TypeScript and a query library (TanStack Query) later is cheap.

---

## 6. Hard truths about the integrations (read before we design them)

| Platform | What is actually possible |
|---|---|
| **Codeforces** | ✅ Has an official public API: `problemset.problems` (metadata + rating), `contest.list` (upcoming contests), `user.info` (rating), `user.status` (a user's submissions). ❌ The API does **not** provide problem statements or test data. We **cannot** legally copy statements or judge Codeforces problems on our servers. |
| **LeetCode** | ⚠️ No official API. The unofficial GraphQL endpoint (`leetcode.com/graphql`) gives problem lists, upcoming contests, a public profile's solved counts, and the contest rating. It can break at any time, and scraping it is a gray area under their ToS. Statements are copyrighted and many are Premium. ❌ No local judging. |
| **Robocontest** | ⚠️ To my knowledge there is no documented public API. The options are respectful scraping of public pages, or (**better**) contacting the Robocontest team for a partnership or API access, which is realistic since you are both Uzbek platforms. |

**What this means for "pulling problems in directly":** the realistic and legal model is
- show the problem **card** on Algo Set (title, difficulty, tags, *our own Uzbek hint / explanation*), with a link that opens the original;
- the user solves it **on that platform**;
- Algo Set **verifies the solve automatically** through the platform's API (for example, Codeforces `user.status`) after the user **links and verifies** their handle;
- points are awarded once verification succeeds.

**Implication for gating:** in the **Python phase**, gating problems should be **our own problems, judged on Algo Set**. This gives instant feedback, works in Uzbek, needs no external account, and is the right difficulty for beginners. External problems fit the **algorithms phase**, as additional required or bonus practice, with verification delays of minutes.

**Combined rating:** the three platforms' ratings are on different scales, so they cannot simply be added. Proposal: convert each platform rating to a **percentile** (or map it onto a common 0–3000 scale with calibrated tables), then take a weighted average where weights depend on how active the user is on each platform. Keep it **separate from internal points**:
- **Algo Set Points (XP):** earned once per problem, scaled by difficulty (e.g. Easy 10 / Medium 25 / Hard 50; for external problems use the CF rating band ≈ rating/100). This measures *learning progress*.
- **Algo Set Rating:** internal contest Elo, shown next to the **Combined External Rating**. This measures *competitive strength*.

---

## 7. Keep / Change / Remove

| Keep | Change | Remove / park |
|---|---|---|
| Django + DRF + Postgres + Next.js stack | Split `core` into apps: `accounts`, `curriculum`, `problems`, `judge`, `progress`, `contests`, `integrations`, `notifications` | `STAGE_C1` judge architecture: replace it with Judge0 |
| User model + roles + email verification | Domain model: add Course/Module/Lesson/LessonProblem and gating | Most of the custom admin studio: use Django Admin + content-as-files |
| `ProblemVersion` / `TestCase` / checker logic | Grading reads only published `TestCase` rows and honors time limits | Legacy JSON test fields on `Problem` (after migration) |
| Publication workflow (useful later for community authors) | XP: once per problem, difficulty-weighted, recorded in a ledger | `_en` columns (until there is a real need) |
| The test suite (extend it) | Lesson content written as Markdown in git and imported | The `seed_algoset` demo data |

---

## 8. Target domain model (core of the restructure)

```
Track (python | algorithms)
 └─ Module (ordered)                     e.g. "3. Shartlar"
     └─ Lesson (ordered, markdown body)  e.g. "3.2 if / elif / else"
         └─ LessonProblem (ordered, required: bool)
              → Problem (internal, judged here)  OR  ExternalProblem (CF / LC / Robo)

UserLessonState(user, lesson, status: locked|unlocked|in_progress|completed, completed_at)
Solve(user, problem|external_problem, first_accepted_at, points_awarded)   ← unique per user+problem
PointsLedger(user, delta, reason, source_id, created_at)                   ← auditable, no double award
LinkedAccount(user, platform, handle, verified_at, rating, max_rating, solved_count, synced_at)
ExternalContest(platform, external_id, title, start_time, duration, url)
NotificationPreference / Notification(user, channel: telegram|email|web, payload, sent_at)
```

**Gating rule (enforced on the server, mirrored in the UI):**
> Lesson *N* is unlocked ⇔ lesson *N-1* is completed.
> A lesson is completed ⇔ the user has read it (scrolled to the end / clicked "O'qib chiqdim") **and** every `required` `LessonProblem` has a `Solve` row.

Completion is **computed by the server** when a qualifying solve is recorded, never toggled by the client. Locked lessons return `403` with the reason. The problem endpoints for locked lessons are also blocked, so users cannot skip ahead through the API.

---

## 9. Step-by-step plan

Each phase ends in something shippable. Time estimates assume one full-time developer.

### Phase 0 — Clean up & secure (≈1 week)
1. Remove `backend/.git`, de-duplicate `requirements.txt`, fix `package.json`, delete `seed_algoset` demo data, and stop auto-seeding in compose.
2. Add a linter/formatter (ruff, prettier) and CI (GitHub Actions: tests + lint).
3. Keep `ENABLE_CODE_EXECUTION=False` in prod until Phase 2.
4. Archive `STAGE_C1_...md` into `docs/archive/`.
5. **Done when:** a clean checkout runs `docker compose up` with migrations only, CI is green, and nothing unsafe is reachable.

### Phase 1 — New learning core with gating (≈2–3 weeks)
1. Create the `curriculum` app (Track/Module/Lesson/LessonProblem) and the `progress` app (UserLessonState, Solve, PointsLedger).
2. Write a data migration from Topic/Lesson to the new models, then drop the old ones.
3. Add the gating service plus API: `GET /tracks/{slug}/map` (with lock state), `GET /lessons/{slug}` (403 if locked), `POST /lessons/{slug}/read`.
4. Make the submission flow create a `Solve` on the first AC → award difficulty points once → re-evaluate lesson completion → unlock the next lesson.
5. Frontend: a course-map page (path view with locked/unlocked/completed states) and a lesson page with the problem list ordered easy → hard and progress shown as "3/5 masala yechildi".
6. Tests: you can't open lesson 2 before finishing lesson 1; a re-solve gives no points; un-completing is impossible.
7. **Done when:** a new user can only walk the path in order, and points match the difficulty table.

### Phase 2 — Safe judge (≈1–2 weeks, can overlap Phase 1)
1. Self-host Judge0 (separate container/VM, no network for submissions). Add a Redis + Celery (or RQ) worker.
2. `Submission` becomes asynchronous: `pending → running → verdict`. The frontend polls, or uses SSE.
3. Grade only against `TestCase` rows of the published version and honor the time and memory limits. Delete the AST blacklist and the in-process runner.
4. Run custom checkers inside the sandbox too.
5. **Done when:** the `io.open` / `getattr` payloads above are harmless, and `ENABLE_CODE_EXECUTION=True` in prod.

### Phase 3 — Python curriculum content (ongoing, the biggest effort, starts now)
1. Content lives in `content/python/NN-module/NN-lesson.md` with frontmatter (slug, order, problems). The `import_content` command syncs it into the DB. Content can be reviewed in pull requests.
2. A **lesson template** to follow for every lesson: maqsad → oddiy tushuntirish → kod namunasi (har satr izohli) → keng tarqalgan xatolar → mini-test (2–3 savol) → masalalar (3–6 ta, oson → qiyin).
3. Python track outline (~12 modules, ~60–80 lessons): kompyuter va dastur nima, Python o'rnatish/birinchi dastur → print/input → o'zgaruvchilar va turlar → arifmetika → satrlar → shartlar → sikllar → ro'yxatlar → tuple/set/dict → funksiyalar → rekursiya → fayllar/xatolar (try/except) → modullar → list comprehension/lambda → OOP asoslari → OOP chuqurroq → iterator/generator → olimpiada uchun Python (tez I/O, sys.stdin, collections, heapq, bisect).
4. Target ~250–400 internal Python problems in total, at least 3 per lesson.
5. Use AI to *draft* both lessons and problems, then have a human Uzbek reviewer check every lesson for clarity and correctness. This is the true bottleneck: budget for it.
6. **Done when:** modules 1–4 are published and reviewed, so a real beginner can study for 2–3 weeks.

### Phase 4 — External accounts & combined rating (≈2 weeks)
1. `integrations` app with one adapter per platform (`CodeforcesClient`, `LeetCodeClient`, `RobocontestClient`). Rate-limited and cached, and **resilient when a platform is down**.
2. Account linking with **ownership verification**. Codeforces: "submit a compilation error to problem X within 5 minutes" or "put token `algoset-7f3a` in your CF first name". LeetCode: "put the token in your profile 'About'". Robocontest: same idea, or via partnership.
3. A periodic sync (Celery beat, every 1–6 hours) updates ratings and solved counts.
4. A combined-rating calculator (percentile-based, documented formula) and a profile card showing all 3 platforms plus the combined value.
5. **Done when:** a user links CF + LC, their stats appear, and the combined rating updates automatically.

### Phase 5 — Algorithms track with external problems (≈ongoing)
1. `ExternalProblem` catalog: CF imported via API (with rating and tags), plus LC and Robocontest lists curated by hand.
2. Algorithms track outline: murakkablik (Big-O) → saralash → binary search → two pointers → prefix sums → stack/queue → hashing → rekursiya/backtracking → greedy → DP (1D → 2D → klassik) → graflar (BFS/DFS → Dijkstra → DSU → MST) → daraxtlar → segment tree/Fenwick → satr algoritmlari → sonlar nazariyasi.
3. Each lesson mixes internal problems (instant verdict) with external ones (verified via API, marked "tekshirilmoqda…").
4. Points for external solves are scaled by the CF rating, or by LC/Robo difficulty.

### Phase 6 — Contest notifications (≈1 week)
1. Sync upcoming contests from CF (`contest.list`), LC (GraphQL), and Robocontest every hour.
2. Channels: **a Telegram bot first** (it is what Uzbek users actually use), then email, then in-app.
3. Users choose which platforms to follow and the reminder timing (24 h / 1 h before).
4. A public "Yaqinlashayotgan musobaqalar" page.

### Phase 7 — Polish & growth
Leaderboards (weekly, by region or school), achievements, streak rewards, internal contests reusing the existing contest code, a mobile-friendly layout, TypeScript migration, analytics (where learners drop off), and community-authored problems using the existing publication workflow.

**Suggested order:** 0 → (1 ∥ 2) → 3 (continuous from week 2) → 4 → 6 → 5 → 7. Notifications (6) come before the algorithms track (5) because they are cheap and bring users back.

---

## 10. Decisions

### Decided (2026-12-21)
- **Gating:** each lesson has *required* problems (easy → hard) that unlock the next lesson, plus optional *bonus* problems worth extra points.
- **External problems:** never required in the Python track. In the algorithms track they may be required (CF / Robocontest, verified via API after account linking).
- **Judge:** self-hosted Judge0 + a simple Celery/RQ queue. The `STAGE_C1` design is archived.
- **Simplify:** drop `_en` fields (Uzbek only), write lessons as Markdown in git, freeze the custom admin studio (use Django Admin).

### Still open
- Robocontest: will you contact them about API/partnership?
- Notifications: Telegram bot first?

### Original questions

1. **External problems inside gating:** should Codeforces/LeetCode/Robocontest problems ever be *required* to unlock a lesson, or only bonus? (I recommend required only in the algorithms track, and only for CF/Robo, whose solves can be verified reliably.)
2. **English:** drop the `_en` fields now (Uzbek only)?
3. **Admin studio:** OK to freeze the custom studio and author content as Markdown in git plus Django Admin?
4. **Judge:** OK with self-hosted Judge0 instead of the in-house design in `STAGE_C1`?
5. **Robocontest:** can you contact them about API or partnership access?
6. **Notifications channel:** is Telegram first acceptable?
7. **"All problems" rule:** should every problem be required, or only the ones marked `required` (with extra "bonus" problems for strong students)? I recommend the latter, so the hardest problems don't permanently block beginners.
