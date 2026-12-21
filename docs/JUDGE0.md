# Code execution: Judge0 + Celery

User code never runs inside the Django process. The flow:

```
POST /api/problems/<slug>/submit/  ->  Submission(status=Pending)
        |  transaction.on_commit
        v
Celery worker (judge.tasks.judge_submission_task)
        |  status=Running
        v
judge.grading.grade()  ->  Judge0Executor  --HTTP-->  judge0-server  ->  judge0-workers (isolate sandbox)
        |
        v
Submission verdict saved  ->  core.services.apply_submission_result()  ->  learning.services.record_internal_solve()
```

The frontend polls `GET /api/submissions/<id>/` until `is_final` is true.
"Run" (`POST /api/problems/<slug>/run/`) uses the same sandbox synchronously; nothing is stored.

## Services (`docker-compose.judge0.yml`)

| Service | Purpose |
|---|---|
| `judge0-server` | Judge0 HTTP API on port 2358 (internal only) |
| `judge0-workers` | Executes programs in `isolate` sandboxes (privileged) |
| `judge0-db`, `judge0-redis` | Judge0's own Postgres and Redis |
| `redis` | Celery broker for our app |
| `worker`, `beat` | Celery worker (grading) and scheduler (stale-job requeue, contest sync, reminders) |

Sandbox limits sent per test: CPU time = problem time limit, wall time = 3x,
memory = problem memory limit, max 32 processes, network disabled.

## Host requirements

* Docker with privileged containers allowed; about 15 GB disk for the image and ~400 MB RAM
  (server + 1 worker + its Postgres/Redis).
* **cgroups: not required by default.** Judge0 1.13's `isolate` only understands cgroup v1,
  which systemd 256+ (e.g. Ubuntu 24.10+) can no longer boot. `JUDGE0_PER_PROCESS_LIMITS=true`
  (the default, set for both Judge0 and Django) makes Judge0 call isolate without cgroups:
  * CPU and wall time limits work as usual (a 3 s loop on a 2 s limit is Time Limit Exceeded).
  * Memory is capped per process as address space. Python/C++ use the problem's limit; Java and
    JavaScript get 512 MB of address space because the JVM and V8 reserve far more than they
    use, and their real heap is capped by flags in `judge0/seeds.rb` (Java `-Xmx128m`,
    Node `--max-old-space-size=192` with an 8 MB stack limit), mounted over Judge0's seed file.
  * Process count (`-p`), no network, read-only system directories still apply.
* On a host that still boots cgroup v1 you may set `JUDGE0_PER_PROCESS_LIMITS=false` for
  whole-box cgroup accounting.
* Docker Desktop on Windows/macOS: run Judge0 on a Linux VM/server and point `JUDGE0_URL` at it.

## Settings

| Variable | Default | Meaning |
|---|---|---|
| `ENABLE_CODE_EXECUTION` | `True` | Master switch |
| `JUDGE0_URL` | empty | Judge0 base URL. Empty = execution disabled with an Uzbek notice |
| `JUDGE0_AUTH_TOKEN` | empty | Sent as `X-Auth-Token`; must equal Judge0 `AUTHN_TOKEN` |
| `JUDGE0_TIMEOUT_SECONDS` | `60` | Max wait for one batch |
| `REDIS_URL` | empty | Celery broker. Empty = grade synchronously in the web process |

Language ids (`JUDGE0_LANGUAGE_IDS`): python3=71, cpp=54, java=62, javascript=63.

## Smoke test

```
docker compose up -d
docker compose exec backend python manage.py shell -c "from judge.executors import get_executor, ExecCase; print(get_executor().run('print(int(input())*2)', 'python3', [ExecCase(stdin='21')]))"
```
Expected: `status='ok'`, `stdout='42\n'`.

## Failure handling

* Judge0 unreachable / slow: the task retries 3 times (5s, 10s, 15s backoff) with
  the submission back in `Pending`; after the last try it becomes `Internal Error`.
* Worker crash: `requeue_stale_submissions` (every 5 min) re-queues submissions stuck
  in Pending/Running for more than 5 minutes. Grading is idempotent (final verdicts are never re-graded).
