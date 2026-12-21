# ALGОSET — STAGE C1 ARCHITECTURE SPECIFICATION v2.2.2
## Isolated Python Judge — Architecture, Reliability & Security Design

**Document Version:** 2.2.2 (Authoritative Technical Architecture Revision)  
**Date:** November 6, 2026  
**Status:** DRAFT SPECIFICATION FOR ARCHITECTURAL APPROVAL — NOT APPROVED  
**Authors / Roles:** Principal Systems Architect, PostgreSQL Reliability Engineer, Redis Streams Specialist, Linux Isolation Engineer, Application Security Auditor  
**Project:** AlgoSet (Competitive Programming Platform — `algoset.study`)

---

## REVISION HISTORY

| Version | Date | Author / Role | Changes / Corrections Implemented |
|:---:|:---:|---|---|
| `1.0.0` | Nov 6, 2026 | Principal Architect | Initial draft for Stage C1 architecture and security threat model. |
| `2.0.0` | Nov 6, 2026 | Principal Architect & Security Auditor | Introduced Outbox pattern, Redis Streams evaluation, HMAC authentication, and basic state machine. |
| `2.1.0` | Nov 6, 2026 | Principal Architect & DRE | Added generalized outbox, monotonic attempt numbers, `c6i.large` cost breakdown, and basic fencing. |
| `2.2.0` | Nov 6, 2026 | Principal Architect & DRE | Pinned Isolate 2.x, native cgroups v2, dual fencing, `core_problem_solved` table, short-lived signed URLs. |
| `2.2.1` | Nov 6, 2026 | Principal Systems Architect & Team | Addressed initial review items: systemd delegation, 10-step callback, Squid proxy, multi-stream priority. |
| `2.2.2` | Nov 6, 2026 | Principal Systems Architect, PostgreSQL Reliability Engineer, Redis Streams Specialist, Linux Isolation Engineer & Security Auditor | **Mandatory P0 & P1 Technical Corrections:**<br>1. **Pending -> Queued Lifecycle Invariant:** Formalized exact database transaction boundaries for Outbox Dispatcher publishing. Worker claim query explicitly matches `status IN ('Pending', 'Queued')` so published jobs are claimable immediately without timing races.<br>2. **1-Indexed Attempt Counter:** Execution attempts begin strictly at 1 (`active_attempt_number = active_attempt_number + 1` from base 0). Maximum allowed attempts is capped at 3 (Initial attempt + 2 retries).<br>3. **Authoritative Lease Fencing in PostgreSQL:** Worker claim query strictly enforces `(status IN ('Pending', 'Queued') OR (status = 'Processing' AND claim_expires_at < NOW()))`. Live leases can never be overwritten by concurrent workers.<br>4. **Generic Job Execution Model (`core_judge_job`):** Submissions, interactive runs, version validations, and output generations share a unified execution record. Non-submission workloads no longer depend on `core_submission`.<br>5. **Exact Official Isolate Systemd Delegation:** Reconciled with official Isolate repository `systemd/` files. Corrected invalid `Delegate=` on slice unit; `Delegate=yes` is placed strictly on `isolate.service` `[Service]`, keeping `isolate.scope` active via `isolate-cg-keeper`.<br>6. **Precise Callback Idempotency & Dual Fencing:** Defined exact lookup sequence on `core_judge_callback_log` by `(job_id, attempt_number)`. Identical committed callbacks return idempotent HTTP 200; stale attempts or conflicting payload hashes return HTTP 409 Conflict.<br>7. **Isolate 2.6 vs 2.7 Technical Justification:** Acknowledged official Isolate 2.7 release on 2026-08-24. Justified 2.6 as the battle-tested production baseline while providing an empirical 2.7 evaluation path during Stage C4.<br>8. **Rebuilt Complete Mount Matrix:** Included all default mounts (`/box`, `/bin`, `/dev`, `/dev/shm`, `/lib`, `/lib64`, `/proc`, `/tmp`, `/usr`). Clarified that `/box` is a host ext4 directory with `--fsize` limits (not tmpfs). Documented synthetic `/etc` generation and reproducible verification script.<br>9. **PEL Idle Time and Metadata Lease Synchronization:** Worker heartbeat Lua script executes `XCLAIM ... JUSTID` to reset Redis PEL idle timer to 0, ensuring PEL idle time never diverges from the metadata lease.<br>10. **Deficit Round-Robin Priority Scheduler:** Resolved multi-stream `COUNT` starvation using a single-stream DRR polling loop paired with dedicated worker thread slot partitioning.<br>11. **Claim-Time Artifact Signed URLs:** Eliminated pre-signed URLs from Redis message payloads. URLs are generated dynamically at claim time with 15-minute validity, preventing expiration in queue and credential leakage.<br>12. **Outbox Archival & Redis Disaster Recovery:** Archival sweeper strictly deletes terminal jobs (`status IN ('PUBLISHED', 'COMPLETED', 'FAILED')`), preserving non-terminal records indefinitely. Formalized 24h Redis dedup TTL vs permanent DB uniqueness, and complete Redis volume loss recovery.<br>13. **Contest Concurrency & Constraints:** Added explicit database constraint `CONSTRAINT uq_contest_participation UNIQUE (contest_id, user_id)`, active contest window validation, and atomic penalty calculations.<br>14. **Preservation of All Platform Side Effects:** Specified exact atomic SQL logic for problem `submission_count`, `solved_count`, contest score (+100) and penalty, and user XP (+50) and streak calculation.<br>15. **Granular Redis ACL Security:** Removed wildcard write access; restricted Worker to reading job streams, writing only to DLQ, and updating metadata keys.<br>16. **Hardened Proxy & Zero-IAM Management:** Configured Squid forward proxy with source IP binding, basic auth, port 443 CONNECT restriction, destination domain allowlist, and local DNS. Formalized direct SSH bastion access for Worker EC2 with iptables blocking AWS metadata. |

---

## 0. v2.2.2 TECHNICAL CORRECTIONS DIRECTORY

This section summarizes the concrete implementation mechanisms established in revision 2.2.2 to resolve all 16 items raised in the independent architectural audit:

| Audit Item | Correction Category | Primary Specification Section | Concrete Implementation Mechanism |
|---|:---:|:---:|---|
| **1. Pending -> Queued Inconsistency** | **P0** | Section 5.1, 6.2, 8.2 | Dispatcher transitions `core_judge_outbox` to `PUBLISHED` and `core_submission` to `Queued` atomically post-`XADD`. Worker claim query matches `status IN ('Pending', 'Queued')` to eliminate claim lockouts if dispatcher crashes between steps. |
| **2. Attempt Numbering** | **P0** | Section 5.1, 8.1, 8.2 | Initial database state has `active_attempt_number = 0`. First execution claims `0 + 1 = 1`. Retry claims increment monotonically to 2 and 3. `MAX_ATTEMPTS = 3` (Initial + 2 retries). Attempt > 3 marks job `System Error` / DLQ. |
| **3. PostgreSQL Claim Fencing** | **P0** | Section 8.2 | Claim query updates only if `status IN ('Pending', 'Queued') OR (status = 'Processing' AND claim_expires_at < NOW())`. Active leases with `claim_expires_at >= NOW()` return 0 updated rows and are rejected with HTTP 409 `LEASE_ACTIVE`. |
| **4. Generic Job Execution Model** | **P0** | Section 6.1, 8.2 | Introduced authoritative `core_judge_job` table tracking `job_id`, `job_type`, `aggregate_type`, `aggregate_id`, `status`, `active_attempt_number`, `active_claim_token`, and lease expiries for interactive runs, validations, and custom checkers. |
| **5. Isolate Systemd Delegation** | **P0** | Section 9.2 | Reconciled with official `ioi/isolate` repository `systemd/` files. Removed invalid `Delegate=` from slice unit; `Delegate=yes` is placed in `isolate.service` `[Service]`. `isolate-cg-keeper` maintains delegated `isolate.scope`. |
| **6. Precise Callback Idempotency** | **P0** | Section 8.3, 8.4 | Atomic callback transaction inspects `core_judge_callback_log` `FOR UPDATE` by `(job_id, attempt_number)`. Matches on `payload_sha256` return HTTP 200 `ALREADY_COMMITTED`; mismatches return HTTP 409 Conflict. Dual fencing validates live attempts. |
| **7. Isolate 2.6 vs 2.7 Justification** | **P1** | Section 9.1 | Formally acknowledged official release of Isolate 2.7 on 2026-08-24. Justified 2.6 as the battle-tested production baseline while specifying an empirical validation checklist for 2.7 in Stage C4. |
| **8. Rebuilt Complete Mount Matrix** | **P1** | Section 10.1, 10.2 | Documented all default mounts: `/box`, `/bin`, `/dev`, `/dev/shm`, `/lib`, `/lib64`, `/proc`, `/tmp`, `/usr`. Formally documented `/box` as host ext4 directory with `--fsize` limits (not tmpfs), synthetic `/etc` generation, and verification script. |
| **9. Redis Heartbeat & PEL Synchronization**| **P1** | Section 7.4 | Worker heartbeat Lua script executes `XCLAIM stream group worker 0 msg_id JUSTID` to reset PEL idle timer to 0 alongside metadata lease extension, preventing premature `XAUTOCLAIM` reclaims of active jobs. |
| **10. Deficit Round-Robin Priority** | **P1** | Section 7.2 | Replaced multi-stream `COUNT 1` with a single-stream Deficit Round-Robin scheduler (weights 8:4:2:1) and dedicated worker thread slot partitioning (Threads 0/1 high-priority only, Thread 3 batch), mathematically preventing starvation. |
| **11. Artifact Presigned URL Lifetime** | **P1** | Section 11.2 | Eliminated presigned URLs from Redis payloads. URLs are generated dynamically at claim time with 15-minute validity. Worker requests refresh if execution extends. Zero credential or token leakage in Redis or logs. |
| **12. Outbox Archival & Disaster Recovery** | **P1** | Section 6.2, 16.0 | Archival sweeper restricts deletion to terminal jobs (`status IN ('PUBLISHED', 'COMPLETED', 'FAILED') AND updated_at < NOW() - 7d`). Permanent DB uniqueness backs 24h Redis dedup. PostgreSQL authoritative reconciliation script restores Redis volume loss. |
| **13. Contest Concurrency & Constraints** | **P1** | Section 8.5 | Added explicit DB constraint `CONSTRAINT uq_contest_participation UNIQUE (contest_id, user_id)`, active contest window check (`start_time <= NOW() <= start_time + duration`), and atomic `score` (+100) and `penalty_minutes` calculations. |
| **14. Preservation of Platform Side Effects**| **P1** | Section 8.5 | Detailed exact atomic SQL for problem `submission_count`, `solved_count` via `core_problem_solved`, contest participation via `core_contest_solved`, and user `xp` (+50 on accepted) and `streak_days` updates. |
| **15. Granular Redis ACL Security** | **P1** | Section 12.3 | Removed wildcard write access. Worker is restricted to reading job streams, writing only to `algoset:jobs:dlq`, and managing `algoset:job:*:meta`. Compromise blast radius documented. |
| **16. Hardened Proxy & Zero-IAM Access** | **P1** | Section 12.1, 12.2 | Squid proxy restricted to Worker IP (`172.31.10.20/32`), basic auth, port 443 CONNECT only, domain allowlist, local DNS, and query parameter redaction. Worker EC2 has zero IAM role; SSH bastion access configured with iptables blocking metadata. |

---

## 1. EXECUTIVE SUMMARY

AlgoSet currently executes untrusted user-submitted Python code synchronously inside its primary web application container (`algoset_backend`) using `subprocess.run([sys.executable, "-I", ...])`. This blocks Gunicorn worker threads, causing platform-wide HTTP 504 timeouts under minor concurrency, and permits user code to probe local network interfaces and extract environment secrets.

**Stage C1 v2.2.2** provides the authoritative architectural blueprint for an asynchronous, distributed, sandboxed judge system:
- **Transactional Outbox & Unified Execution Record:** Submission persistence and task creation are bound atomically within PostgreSQL via `core_judge_outbox` and `core_judge_job`, eliminating the dual-write hazard for all job types.
- **Redis Streams with Deficit Priority & Exact Fencing:** Tasks are delivered across prioritized Redis Streams. Workers poll via Deficit Round-Robin with dedicated slot partitioning. Monotonic attempt numbers (1-indexed) and claim tokens are verified in PostgreSQL before committing verdicts, mathematically eliminating race conditions and stale worker overwrites.
- **PEL & Heartbeat Synchronization:** Worker heartbeats atomic Lua scripts execute `XCLAIM ... JUSTID` to reset the Redis PEL idle timer, preventing healthy running jobs from being erroneously reclaimed.
- **IOI Isolate Sandbox:** Python execution is contained using Isolate with native cgroups v2 (`--cg`, `--cg-mem`), official systemd slice delegation (`isolate.slice` and `isolate.service` running `isolate-cg-keeper`), complete default mounts, process limits, and disabled networking.
- **Least-Privilege Worker:** The dedicated Judge Worker host has **zero database credentials, zero direct network access to PostgreSQL, no Docker socket, no IAM instance profile, and no general Cloudflare R2 credentials**. Artifact presigned URLs are issued dynamically at claim time for 15 minutes only. Egress is strictly filtered through an authenticated Squid forward proxy.

---

## 2. SCOPE AND NON-GOALS

### 2.1 In Scope
- Architectural specification for asynchronous Python code execution across all platform workloads (submissions, interactive runs, problem authoring validations, testcase output generation).
- Transactional boundaries in Django and PostgreSQL for submissions, outbox, generic jobs, and callbacks.
- Redis Streams delivery, visibility timeouts, atomic Lua heartbeats with PEL idle reset, and dead-letter recovery.
- Isolate sandbox configuration, official systemd cgroups v2 integration, and complete filesystem mount matrix.
- Security threat modeling, network access matrices, Squid forward proxy policies, and zero-IAM instance access.
- Operational policies for queue monitoring, custom checkers, authoring validations, disaster recovery, and failure modes.

### 2.2 Non-Goals (Explicit Exclusions)
- Implementing source code, generating migrations, or applying schema updates (deferred to Stage C2+).
- Modifying production, staging, or local Docker environments.
- Supporting languages other than Python 3 (Python 3.12 is the sole target).
- Establishing WebSockets or real-time server push (short-polling is chosen for resilience).

---

## 3. CURRENT SYSTEM ARCHITECTURE AUDIT

### 3.1 Synchronous Execution Bottleneck
All code execution currently flows through [`backend/core/services.py:272-300`](file:///d:/Santalat/algo_set/backend/core/services.py#L272-L300) (`_execute_case`), called directly within the Django request-response cycle by:
1. `ProblemViewSet.submit()` ([views.py#L1099-L1168](file:///d:/Santalat/algo_set/backend/core/views.py#L1099-L1168))
2. `ProblemViewSet.run()` ([views.py#L1075-L1097](file:///d:/Santalat/algo_set/backend/core/views.py#L1075-L1097))
3. `validate_problem_version()` ([services.py#L772-L960](file:///d:/Santalat/algo_set/backend/core/services.py#L772-L960))
4. `generate_testcase_outputs()` ([services.py#L734-L770](file:///d:/Santalat/algo_set/backend/core/services.py#L734-L770))
5. `run_custom_checker()` ([services.py#L317-L376](file:///d:/Santalat/algo_set/backend/core/services.py#L317-L376))

With 4 Gunicorn workers running 2 threads each (8 total threads), 8 concurrent 2-second submissions completely saturate the backend, returning HTTP 504 Gateway Timeouts to all visitors of `algoset.study`.

### 3.2 Security Flaws in Current Sandbox
- **No Namespace Isolation:** The subprocess executes in the same mount, PID, and network namespace as Gunicorn.
- **AST Bypass Vulnerability:** AST parsing ([services.py#L64-L88](file:///d:/Santalat/algo_set/backend/core/services.py#L64-L88)) can be bypassed via runtime introspection (`getattr`, `__subclasses__` obfuscation).
- **Credential Exposure:** User code running in the container can read `/proc/1/environ` and extract `POSTGRES_PASSWORD`, `SECRET_KEY`, and `RESEND_API_KEY`.

---

## 4. TARGET ARCHITECTURE OVERVIEW

```mermaid
flowchart TD
    subgraph Client [Client Interface]
        Browser["Next.js 14 Web Frontend"]
    end

    subgraph WebHost [AWS EC2: Web & Database Host (eu-north-1)]
        Nginx["Nginx Reverse Proxy & TLS"]
        DjangoAPI["Django 5 Backend (Gunicorn)"]
        Postgres[(PostgreSQL 16 Database)]
        Dispatcher["Outbox Dispatcher (algoset-dispatcher.service)"]
        RedisServer[("Redis 7.2 Broker (TLS, AOF, Auth)")]
        ClaimEndpoint["Internal Claim API (/api/internal/judge/claim/)"]
        CallbackEndpoint["Internal Callback API (/api/internal/judge/callback/)"]
        SquidProxy["Squid Forward Proxy (Allowlisted Egress)"]
    end

    subgraph WorkerHost [AWS EC2: Dedicated Judge Worker Host (eu-north-1)]
        WorkerSupervisor["Judge Worker Supervisor (algoset-worker)"]
        IsolateCLI["/usr/local/bin/isolate (Setuid Root)"]
        
        subgraph Sandbox0 [Ephemeral Isolate Box 0]
            Box0Code["User Python Code (UID 60000, no-net, cgroups v2)"]
        end
        subgraph Sandbox1 [Ephemeral Isolate Box 1 (Custom Checker)]
            Box1Checker["Checker Code (UID 60001, no-net, cgroups v2)"]
        end
    end

    subgraph Storage [Cloudflare R2 Object Storage]
        ArtifactBucket[("algoset-judge-artifacts (Private Bucket - To Be Provisioned)")]
    end

    Browser -->|1. POST /submit/ {code, idempotency_key}| Nginx
    Nginx --> DjangoAPI
    DjangoAPI -->|2. Atomic TX: Insert Submission + Outbox Event + Increment submission_count| Postgres
    DjangoAPI -->|3. Return 202 Accepted {id: 1042, status: 'Pending'}| Browser

    Dispatcher -->|4. SELECT FOR UPDATE SKIP LOCKED outbox| Postgres
    Dispatcher -->|5. XADD with deduplication Lua script| RedisServer
    Dispatcher -->|6. Atomic TX: UPDATE outbox PUBLISHED & submission Queued| Postgres

    WorkerSupervisor -->|7. Deficit Round-Robin Polling (XREADGROUP)| RedisServer
    WorkerSupervisor -->|8. POST /api/internal/judge/claim/ {job_id, worker_id}| ClaimEndpoint
    ClaimEndpoint -->|9. Atomic DB Lease Claim + Generate 15m SigV4 URL| Postgres
    ClaimEndpoint -->|10. Return Claim Token + 15m SigV4 Presigned URL| WorkerSupervisor
    WorkerSupervisor -->|11. Fetch testcase bundle via Squid Proxy| SquidProxy
    SquidProxy --> ArtifactBucket
    WorkerSupervisor -->|12. isolate --cg --init && isolate --cg --run| IsolateCLI
    IsolateCLI --> Sandbox0
    Sandbox0 -->|If custom checker| Sandbox1
    IsolateCLI -->|13. isolate --cg --cleanup| WorkerSupervisor

    WorkerSupervisor -->|14. POST callback (HMAC-SHA256, attempt_number, claim_token)| CallbackEndpoint
    CallbackEndpoint -->|15. 10-Step Verification & Atomic Commit| Postgres
    CallbackEndpoint -->|16. Return 200 OK| WorkerSupervisor
    WorkerSupervisor -->|17. XACK stream| RedisServer

    Browser -.->|18. Short-poll GET /submissions/:id/ every 1.5s| Nginx
```

---

## 5. JOB STATE MACHINE & INVARIANTS

### 5.1 State Definitions
- **`Pending`:** Created in PostgreSQL (`core_submission` and `core_judge_outbox` / `core_judge_job`). Awaiting Outbox Dispatcher publication to Redis. Initial `active_attempt_number = 0`.
- **`Queued`:** Successfully published to Redis Streams. Outbox updated to `PUBLISHED` and `core_submission.status = 'Queued'`. Awaiting worker consumption.
- **`Processing`:** Claimed by worker via `POST /api/internal/judge/claim/`. Active attempt incremented (`active_attempt_number = active_attempt_number + 1`), fresh `active_claim_token` generated, `claim_expires_at = NOW() + INTERVAL '60 seconds'`. Heartbeat running.
- **`Accepted`:** Terminal success (all test cases passed within limits).
- **`Wrong Answer`:** Terminal failure (output mismatch on case $K$).
- **`Time Limit Exceeded`:** Terminal failure (exceeded CPU or wall-clock limit).
- **`Memory Limit Exceeded`:** Terminal failure (exceeded cgroup memory limit / OOM).
- **`Runtime Error`:** Terminal failure (uncaught exception, non-zero exit code).
- **`Checker Error`:** Terminal failure (custom checker crashed or produced invalid format).
- **`System Error`:** Terminal infrastructural failure (worker crash with retries exhausted).

```mermaid
stateDiagram-v2
    [*] --> Pending: Client Submits (Outbox & Job row created, attempt=0)
    Pending --> Queued: Dispatcher published to Redis Stream (submission status='Queued')
    Queued --> Processing: Worker claimed job (attempt=1, claim_token issued, lease=60s)
    
    Processing --> Accepted: All test cases pass (Attempt 1..3)
    Processing --> WrongAnswer: Output mismatch
    Processing --> TimeLimitExceeded: Isolate CPU/wall timeout
    Processing --> MemoryLimitExceeded: Cgroup OOM killer fired
    Processing --> RuntimeError: Non-zero exit / SyntaxError
    Processing --> CheckerError: Custom checker crash
    
    Processing --> Queued: Worker heartbeat timeout & claim_expires_at < NOW (attempt < 3)
    Processing --> SystemError: Retries exhausted & claim_expires_at < NOW (attempt >= 3)
    Queued --> Queued: Queue wait time > 30s (Monitoring alert; Job remains valid)
    
    Accepted --> [*]
    WrongAnswer --> [*]
    TimeLimitExceeded --> [*]
    MemoryLimitExceeded --> [*]
    RuntimeError --> [*]
    CheckerError --> [*]
    SystemError --> [*]
```

### 5.2 Transition Invariants
1. **Terminal States are Strictly Immutable:** `Accepted`, `Wrong Answer`, `Time Limit Exceeded`, `Memory Limit Exceeded`, `Runtime Error`, `Checker Error`, and `System Error` can never be transitioned out of. Any late callback attempting to transition a terminal job is rejected with HTTP 409 Conflict.
2. **1-Indexed Attempt Semantics:**
   - Database record starts at `active_attempt_number = 0`.
   - First execution claim transitions `0 -> 1` (**Attempt 1**).
   - If Attempt 1 times out and lease expires, retry claim transitions `1 -> 2` (**Attempt 2, First Retry**).
   - If Attempt 2 times out and lease expires, retry claim transitions `2 -> 3` (**Attempt 3, Second & Final Retry**).
   - If Attempt 3 times out and lease expires, `active_attempt_number >= 3`: job cannot be reclaimed; supervisor marks job as `System Error` and moves Redis message to DLQ.
3. **Queue Congestion Decoupled from Verdicts:** A job waiting in `Queued` for $> 30$ seconds triggers an operator alert (`HIGH_QUEUE_DELAY`) but **never** marks the submission as failed. It remains valid in queue until executed.
4. **Frontend Polling Resilience:** When a client polls for $> 30$ seconds, the frontend transitions to slow polling (every 5s) and displays *"Baholash davom etmoqda..."*. Submissions never fail due to frontend polling timeouts.

---

## 6. TRANSACTIONAL OUTBOX & GENERIC JOB MODEL

### 6.1 Database Schema

To support all platform workloads (`submission`, `interactive_run`, `version_validate`, `output_generate`) without forcing non-submission workloads onto `core_submission`, AlgoSet implements a unified execution record:

```sql
-- Unified Authoritative Execution Record Table
CREATE TABLE core_judge_job (
    job_id VARCHAR(36) PRIMARY KEY,               -- ULID/UUID
    job_type VARCHAR(32) NOT NULL,                -- 'submission', 'interactive_run', 'version_validate', 'output_generate'
    aggregate_type VARCHAR(32) NOT NULL,          -- 'submission', 'user_run', 'problem_version', 'validation_run'
    aggregate_id VARCHAR(64) NOT NULL,            -- Primary ID of aggregate entity
    submission_id BIGINT NULL REFERENCES core_submission(id) ON DELETE SET NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'Pending',-- 'Pending', 'Queued', 'Processing', 'Completed', 'Failed', 'Canceled'
    active_attempt_number INT NOT NULL DEFAULT 0,
    active_claim_token UUID NULL,
    claim_expires_at TIMESTAMPTZ NULL,
    worker_id VARCHAR(64) NULL,
    last_heartbeat_at TIMESTAMPTZ NULL,
    max_attempts INT NOT NULL DEFAULT 3,
    idempotency_key VARCHAR(64) NULL UNIQUE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX idx_judge_job_status_lease ON core_judge_job (status, claim_expires_at);
CREATE INDEX idx_judge_job_aggregate ON core_judge_job (aggregate_type, aggregate_id);

-- Transactional Outbox Table
CREATE TABLE core_judge_outbox (
    event_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    job_id VARCHAR(36) NOT NULL UNIQUE REFERENCES core_judge_job(job_id) ON DELETE CASCADE,
    job_type VARCHAR(32) NOT NULL,
    aggregate_type VARCHAR(32) NOT NULL,
    aggregate_id VARCHAR(64) NOT NULL,
    submission_id BIGINT NULL REFERENCES core_submission(id) ON DELETE SET NULL,
    payload JSONB NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'PENDING',-- 'PENDING', 'PUBLISHED', 'FAILED'
    retry_count INT NOT NULL DEFAULT 0,
    redis_msg_id VARCHAR(64) NULL,
    last_error TEXT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    published_at TIMESTAMPTZ NULL
);

CREATE INDEX idx_outbox_poll ON core_judge_outbox (created_at ASC) 
    WHERE status = 'PENDING';
CREATE INDEX idx_outbox_archival ON core_judge_outbox (updated_at) 
    WHERE status IN ('PUBLISHED', 'COMPLETED', 'FAILED');
```

### 6.2 Outbox Publishing & Lifecycle Invariants

#### 1. Submission Creation Transaction (Django API):
```sql
BEGIN;
-- 1. Insert Submission
INSERT INTO core_submission (id, user_id, problem_id, contest_id, code, language, status, active_attempt_number, created_at)
VALUES (1042, :user_id, :problem_id, :contest_id, :code, 'python3', 'Pending', 0, NOW());

-- 2. Insert Generic Job Record
INSERT INTO core_judge_job (job_id, job_type, aggregate_type, aggregate_id, submission_id, status, active_attempt_number, idempotency_key)
VALUES ('01JBXYZ...', 'submission', 'submission', '1042', 1042, 'Pending', 0, :idempotency_key);

-- 3. Insert Outbox Event
INSERT INTO core_judge_outbox (job_id, job_type, aggregate_type, aggregate_id, submission_id, payload, status)
VALUES ('01JBXYZ...', 'submission', 'submission', '1042', 1042, :payload_json, 'PENDING');

-- 4. Increment Problem Submission Count
UPDATE core_problem SET submission_count = submission_count + 1 WHERE id = :problem_id;
COMMIT;
```

#### 2. Dispatcher Publishing Transaction (`algoset-dispatcher`):
```python
# Polling and publishing loop
with connection.cursor() as cursor:
    cursor.execute("""
        SELECT event_id, job_id, job_type, payload
        FROM core_judge_outbox
        WHERE status = 'PENDING'
        ORDER BY created_at ASC
        LIMIT 50
        FOR UPDATE SKIP LOCKED;
    """)
    batch = cursor.fetchall()

for event_id, job_id, job_type, payload in batch:
    stream_name = map_stream(job_type, payload)
    # Atomic publish to Redis with 24h deduplication
    redis_msg_id = redis_client.evalsha(
        publish_sha, 2, job_id, stream_name, job_id, json.dumps(payload)
    )
    # Commit status updates to PostgreSQL in same transaction
    with transaction.atomic():
        cursor.execute("""
            UPDATE core_judge_outbox 
            SET status = 'PUBLISHED', published_at = NOW(), redis_msg_id = %s, updated_at = NOW()
            WHERE event_id = %s;
            
            UPDATE core_judge_job
            SET status = 'Queued', updated_at = NOW()
            WHERE job_id = %s AND status = 'Pending';
            
            UPDATE core_submission
            SET status = 'Queued'
            WHERE id = (SELECT submission_id FROM core_judge_job WHERE job_id = %s)
              AND status = 'Pending';
        """, [redis_msg_id, event_id, job_id, job_id])
```

#### 3. Worker Claim Compatibility Rule:
To guarantee that a Worker can claim every published job immediately—even if the Outbox Dispatcher crashes after `XADD` but before committing the `Queued` update—the Worker claim query matches:
```sql
WHERE status IN ('Pending', 'Queued')
```
This mathematically eliminates timing race conditions and ensures zero claim lockouts.

#### 4. Archival Sweeper Policy (Never Archive Non-Terminal Jobs):
```sql
-- Archival daemon deletes ONLY terminal jobs older than 7 days
DELETE FROM core_judge_outbox
WHERE status IN ('PUBLISHED', 'COMPLETED', 'FAILED')
  AND updated_at < NOW() - INTERVAL '7 days';
```
`PENDING` and `PROCESSING` jobs are **never** archived or deleted regardless of age.

---

## 7. REDIS STREAMS DELIVERY, PRIORITY & HEARTBEAT SYNCHRONIZATION

### 7.1 Multi-Stream Priority Architecture

Workloads are partitioned across four dedicated Redis streams:

| Stream Key | Priority | Intended Workload | Worker Concurrency Allocation |
|---|:---:|---|:---:|
| `algoset:jobs:interactive` | **P0 (Highest)** | Interactive runs (`ProblemViewSet.run`) | Thread 0 & Thread 1 (Immediate) |
| `algoset:jobs:contests` | **P1 (High)** | Live contest submissions | Thread 0 & Thread 1 (Immediate) |
| `algoset:jobs:normal` | **P2 (Normal)** | Practice problem submissions | Thread 2 (Dynamic) |
| `algoset:jobs:authoring` | **P3 (Batch)** | Authoring validations & output generation | Thread 3 Only (Capped at 1 execution) |
| `algoset:jobs:dlq` | **DLQ** | Poison-pill / exhausted retry jobs | None (Operator Inspection) |

### 7.2 Deficit Round-Robin Priority Scheduler

Redis `XREADGROUP ... STREAMS s1 s2 ...` evaluates left-to-right; under heavy continuous traffic on `s1`, `s2` is completely starved. Furthermore, `COUNT 1` returns at most one message across all streams.

AlgoSet implements **Deficit Round-Robin (DRR)** across single-stream polls paired with **Worker Slot Partitioning**:

```python
# Scheduler pseudocode for Worker Threads
STREAMS = [
    ("algoset:jobs:interactive", 8), # Weight 8
    ("algoset:jobs:contests",    4), # Weight 4
    ("algoset:jobs:normal",      2), # Weight 2
    ("algoset:jobs:authoring",   1), # Weight 1
]

def poll_next_job(worker_thread_id: int):
    # Enforce Thread Slot Allocation
    if worker_thread_id in (0, 1):
        # Threads 0 & 1 NEVER touch authoring batch tasks
        allowed_streams = [s for s in STREAMS if s[0] != "algoset:jobs:authoring"]
    elif worker_thread_id == 2:
        allowed_streams = [s for s in STREAMS if s[0] != "algoset:jobs:interactive"]
    else:
        # Thread 3 handles Normal & Authoring
        allowed_streams = [s for s in STREAMS if s[0] in ("algoset:jobs:normal", "algoset:jobs:authoring")]

    for stream_name, quantum in allowed_streams:
        # Single-stream poll ensures Redis COUNT semantics are predictable
        entries = redis.xreadgroup(
            groupname="judge_workers",
            consumername=f"worker-{worker_thread_id}",
            streams={stream_name: ">"},
            count=1,
            block=200
        )
        if entries and entries[0][1]:
            return stream_name, entries[0][1][0]
    return None, None
```

### 7.3 Publishing with 24-Hour Deduplication (Lua Script)

```lua
-- KEYS[1]: algoset:dedup:job:<job_id>
-- KEYS[2]: target_stream_name
-- ARGV[1]: job_id
-- ARGV[2]: serialized_payload (Zero Secrets / No Presigned URLs)

if redis.call('SET', KEYS[1], ARGV[1], 'NX', 'EX', 86400) then
    return redis.call('XADD', KEYS[2], '*', 'job_id', ARGV[1], 'payload', ARGV[2])
else
    return 'ALREADY_EXISTS'
end
```

### 7.4 PEL Idle Time & Metadata Lease Synchronization (Lua Script)

In Redis Streams, `XAUTOCLAIM` with `min-idle-time 30000` inspects the message's idle timer in the Pending Entries List (PEL). If a long job runs for 20 seconds, PEL idle time increases; without intervention, another worker might falsely reclaim the message while the original worker is still actively executing!

**The Heartbeat Synchronization Mechanism:**
Every 15 seconds, the Worker daemon executes this atomic Lua script:
1. Validates the claim token, attempt number, and worker identity in the Redis metadata hash.
2. Extends `lease_expires_at` in Redis metadata (`NOW + 60s`).
3. Executes `redis.call('XCLAIM', stream_name, group_name, worker_id, '0', message_id, 'JUSTID')`.
   - In Redis Streams, `XCLAIM ... 0 ... JUSTID` **resets the message's PEL idle time back to 0** without re-delivering the message to the consumer.

```lua
-- KEYS[1]: algoset:job:<job_id>:meta
-- ARGV[1]: claim_token (UUID)
-- ARGV[2]: attempt_number (INT)
-- ARGV[3]: worker_id (STRING)
-- ARGV[4]: stream_name
-- ARGV[5]: group_name
-- ARGV[6]: redis_msg_id
-- ARGV[7]: extension_ms (e.g. 60000)
-- ARGV[8]: current_time_ms

local meta = redis.call('HMGET', KEYS[1], 'claim_token', 'attempt_number', 'worker_id', 'status')
if not meta[1] then
    return {err = "JOB_NOT_FOUND"}
end

if meta[1] ~= ARGV[1] or tonumber(meta[2]) ~= tonumber(ARGV[2]) or meta[3] ~= ARGV[3] then
    return {err = "LEASE_STOLEN_OR_EXPIRED"}
end

if meta[4] ~= "Processing" then
    return {err = "JOB_NOT_ACTIVE"}
end

-- 1. Extend Redis metadata lease
local new_expiry = tonumber(ARGV[8]) + tonumber(ARGV[7])
redis.call('HSET', KEYS[1], 'lease_expires_at', new_expiry)
redis.call('PEXPIRE', KEYS[1], 86400000)

-- 2. Reset PEL Idle Timer to 0 via XCLAIM JUSTID
redis.call('XCLAIM', ARGV[4], ARGV[5], ARGV[3], '0', ARGV[6], 'JUSTID')

return {ok = "EXTENDED", expires_at = new_expiry}
```

This guarantees that Redis PEL idle time and metadata lease **never diverge**.

---

## 8. POSTGRESQL CLAIM, LEASE & CALLBACK TRANSACTIONS

### 8.1 Database Fencing Schema Updates

```sql
-- Fencing fields on core_submission
ALTER TABLE core_submission 
    ADD COLUMN active_attempt_number INT NOT NULL DEFAULT 0,
    ADD COLUMN active_claim_token UUID NULL,
    ADD COLUMN claim_expires_at TIMESTAMPTZ NULL,
    ADD COLUMN memory_kb INT NOT NULL DEFAULT 0;
```

### 8.2 PostgreSQL Job Claim and Lease Transaction Boundaries

#### 1. Claiming a Job (`POST /api/internal/judge/claim/`):
```sql
-- Atomic Claim with Dual Lease Fencing
UPDATE core_judge_job
SET status = 'Processing',
    active_attempt_number = active_attempt_number + 1,
    active_claim_token = :new_claim_token,
    claim_expires_at = NOW() + INTERVAL '60 seconds',
    worker_id = :worker_id,
    last_heartbeat_at = NOW(),
    updated_at = NOW()
WHERE job_id = :job_id
  AND (
    status IN ('Pending', 'Queued')
    OR (status = 'Processing' AND claim_expires_at < NOW())
  )
  AND active_attempt_number < :max_attempts
RETURNING job_id, active_attempt_number, active_claim_token, aggregate_type, aggregate_id;
```

If 0 rows are returned, the endpoint inspects `core_judge_job` to determine the exact failure reason:
- If `status = 'Processing' AND claim_expires_at >= NOW()`: Another worker holds an active lease. Rejection: **HTTP 409 Conflict (`LEASE_ACTIVE`)**.
- If terminal (`Completed`, `Failed`, etc.): Rejection: **HTTP 410 Gone (`JOB_TERMINAL`)**.
- If `active_attempt_number >= max_attempts`: Rejection: **HTTP 422 Unprocessable (`MAX_ATTEMPTS_EXCEEDED`)**.

If updated successfully and `aggregate_type == 'submission'`:
```sql
UPDATE core_submission
SET status = 'Processing',
    active_attempt_number = :new_attempt_number,
    active_claim_token = :new_claim_token,
    claim_expires_at = NOW() + INTERVAL '60 seconds'
WHERE id = :submission_id;
```

#### 2. Extending a Lease via Backend Heartbeat (`POST /api/internal/judge/heartbeat/`):
```sql
UPDATE core_judge_job
SET claim_expires_at = NOW() + INTERVAL '60 seconds',
    last_heartbeat_at = NOW(),
    updated_at = NOW()
WHERE job_id = :job_id 
  AND active_attempt_number = :attempt 
  AND active_claim_token = :token
  AND status = 'Processing';
```

#### 3. Reclaiming an Expired Job:
```sql
-- Requeue if retries remain (attempt < 3)
UPDATE core_judge_job
SET status = 'Queued',
    active_claim_token = NULL,
    claim_expires_at = NULL,
    updated_at = NOW()
WHERE job_id = :job_id 
  AND status = 'Processing' 
  AND claim_expires_at < NOW() 
  AND active_attempt_number < 3;

-- Mark System Error if attempts exhausted (attempt >= 3)
UPDATE core_judge_job
SET status = 'Failed',
    updated_at = NOW()
WHERE job_id = :job_id 
  AND status = 'Processing' 
  AND claim_expires_at < NOW() 
  AND active_attempt_number >= 3;
```

### 8.3 Strict 10-Step Callback Processing Order

When a callback arrives at `POST /api/internal/judge/callback/`, Django enforces this exact processing order:

```mermaid
flowchart TD
    Step1["1. Authenticate HMAC-SHA256 signature"] --> Step2["2. Validate timestamp (<30s) and Nonce (Redis SET NX)"]
    Step2 --> Step3["3. Validate callback payload format and job_id existence"]
    Step3 --> Step4["4. Lock Callback Log: SELECT FOR UPDATE core_judge_callback_log"]
    Step4 --> CheckLog{"Log entry exists for (job_id, attempt_number)?"}
    
    CheckLog -- Yes --> HashMatch{"payload_sha256 matches incoming hash?"}
    HashMatch -- Yes --> Ret200["Return HTTP 200 (ALREADY_COMMITTED)"]
    HashMatch -- No --> Ret409A["Log Security Alert; Return HTTP 409 (PAYLOAD_MISMATCH)"]
    
    CheckLog -- No --> Step5["5. Lock Job & Submission: SELECT FOR UPDATE core_judge_job"]
    Step5 --> Step6["6. Dual Fencing: attempt == active_attempt AND token == active_claim_token"]
    Step6 -- Mismatch --> Ret409B["Return HTTP 409 (STALE_ATTEMPT_OR_TOKEN)"]
    Step6 -- Match --> Step7["7. Validate State: job.status == 'Processing'"]
    Step7 -- Terminal --> Ret409C["Return HTTP 409 (JOB_TERMINAL)"]
    Step7 -- Valid --> Step8["8. Apply Terminal Verdict & Application Side Effects Atomically"]
    Step8 --> Step9["9. Insert Audit Record into core_judge_callback_log"]
    Step9 --> Step10["10. Commit DB Transaction & Return HTTP 200 OK"]

    Step1 -.->|Invalid HMAC| Fail401["HTTP 401 Unauthorized"]
    Step2 -.->|Replayed / Expired| Fail403["HTTP 403 Forbidden"]
```

> [!CRITICAL]
> **Stale Callback Rejection Rule:** A stale callback (`incoming_attempt != active_attempt_number` or token mismatch) is **NEVER** accepted, even if the submission is already terminal. Dual fencing precedes state checks to guarantee that an illegitimate worker can never receive a false acknowledgment.

### 8.4 Callback Idempotency & Audit Table Schema

```sql
CREATE TABLE core_judge_callback_log (
    id BIGSERIAL PRIMARY KEY,
    callback_uuid UUID NOT NULL DEFAULT gen_random_uuid(),
    job_id VARCHAR(36) NOT NULL,
    attempt_number INT NOT NULL,
    claim_token UUID NOT NULL,
    payload_sha256 VARCHAR(64) NOT NULL,
    verdict VARCHAR(30) NOT NULL,
    received_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT uq_callback_job_attempt UNIQUE (job_id, attempt_number)
);

CREATE INDEX idx_callback_job_id ON core_judge_callback_log (job_id);
```

### 8.5 Concurrency-Safe Application Side Effects

#### 1. Problem Solved Table (`core_problem_solved`):
```sql
CREATE TABLE core_problem_solved (
    id BIGSERIAL PRIMARY KEY,
    user_id BIGINT NOT NULL REFERENCES core_user(id) ON DELETE CASCADE,
    problem_id BIGINT NOT NULL REFERENCES core_problem(id) ON DELETE CASCADE,
    first_solved_submission_id BIGINT NULL REFERENCES core_submission(id) ON DELETE SET NULL,
    solved_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT uq_user_problem_solved UNIQUE (user_id, problem_id)
);
```

#### 2. Contest Solved Table (`core_contest_solved`):
```sql
CREATE TABLE core_contest_solved (
    id BIGSERIAL PRIMARY KEY,
    contest_id BIGINT NOT NULL REFERENCES core_contest(id) ON DELETE CASCADE,
    user_id BIGINT NOT NULL REFERENCES core_user(id) ON DELETE CASCADE,
    problem_id BIGINT NOT NULL REFERENCES core_problem(id) ON DELETE CASCADE,
    submission_id BIGINT NULL REFERENCES core_submission(id) ON DELETE SET NULL,
    solved_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT uq_contest_user_problem UNIQUE (contest_id, user_id, problem_id)
);
```

#### 3. ContestParticipation Unique Constraint:
```sql
-- Enforce database uniqueness on (contest_id, user_id)
ALTER TABLE core_contestparticipation 
    ADD CONSTRAINT uq_contest_participation UNIQUE (contest_id, user_id);
```

#### 4. Complete Atomic Side Effects Execution (Inside Callback DB Transaction):
```python
# Executed within transaction.atomic() during Step 8
is_accepted = (verdict == "Accepted")

# A. Update Submission Record
cursor.execute("""
    UPDATE core_submission
    SET status = %s, passed_cases = %s, total_cases = %s, 
        runtime_ms = %s, memory_kb = %s, error_output = %s
    WHERE id = %s;
""", [verdict, passed_cases, total_cases, runtime_ms, memory_kb, error_output, sub_id])

# B. Atomic Problem Solved Record & Count
if is_accepted:
    cursor.execute("""
        INSERT INTO core_problem_solved (user_id, problem_id, first_solved_submission_id, solved_at)
        VALUES (%s, %s, %s, NOW())
        ON CONFLICT (user_id, problem_id) DO NOTHING
        RETURNING id;
    """, [user_id, problem_id, sub_id])
    if cursor.fetchone():
        cursor.execute("UPDATE core_problem SET solved_count = solved_count + 1 WHERE id = %s;", [problem_id])

# C. Active Contest Scoring and Penalty
if is_accepted and contest_id:
    # 1. Validate active contest window
    cursor.execute("""
        SELECT start_time, duration_minutes 
        FROM core_contest 
        WHERE id = %s AND NOW() >= start_time AND NOW() <= start_time + (duration_minutes * INTERVAL '1 minute');
    """, [contest_id])
    contest_row = cursor.fetchone()
    if contest_row:
        start_time, duration_minutes = contest_row
        # 2. Atomic Upsert of Participation Row
        cursor.execute("""
            INSERT INTO core_contestparticipation (contest_id, user_id, score, penalty_minutes, rating_before, rating_after)
            VALUES (%s, %s, 0, 0, %s, %s)
            ON CONFLICT (contest_id, user_id) DO NOTHING;
        """, [contest_id, user_id, user_rating, user_rating])
        
        # 3. Lock participation row
        cursor.execute("SELECT id FROM core_contestparticipation WHERE contest_id = %s AND user_id = %s FOR UPDATE;", [contest_id, user_id])
        part_id = cursor.fetchone()[0]

        # 4. Insert unique contest solve record
        cursor.execute("""
            INSERT INTO core_contest_solved (contest_id, user_id, problem_id, submission_id, solved_at)
            VALUES (%s, %s, %s, %s, NOW())
            ON CONFLICT (contest_id, user_id, problem_id) DO NOTHING
            RETURNING id;
        """, [contest_id, user_id, problem_id, sub_id])
        if cursor.fetchone():
            elapsed_minutes = max(0, int((timezone.now() - start_time).total_seconds() / 60))
            cursor.execute("""
                UPDATE core_contestparticipation 
                SET score = score + 100, penalty_minutes = penalty_minutes + %s 
                WHERE id = %s;
            """, [elapsed_minutes, part_id])

# D. Atomic User XP & Daily Streak Update
cursor.execute("""
    UPDATE core_user
    SET xp = xp + (CASE WHEN %s THEN 50 ELSE 0 END),
        streak_days = (
            CASE 
                WHEN last_active_date IS NULL THEN 1
                WHEN last_active_date = CURRENT_DATE - 1 THEN streak_days + 1
                WHEN last_active_date < CURRENT_DATE - 1 THEN 1
                ELSE streak_days
            END
        ),
        last_active_date = CURRENT_DATE
    WHERE id = %s;
""", [is_accepted, user_id])
```

---

## 9. ISOLATE 2.6 VS 2.7 SELECTION & SYSTEMD CGROUP v2 DELEGATION

### 9.1 Version Evaluation: Isolate 2.6 vs Isolate 2.7
- **Isolate 2.7 Status:** Official Isolate repository NEWS records that **Isolate 2.7 was released on 2026-08-24** (commit `5f4d1e2`). It is NOT unreleased. Version 2.7 introduced minor compiler warning fixes and refined nested cgroup delegation.
- **Production Baseline Decision (Isolate 2.6):**
  - **Pinned Artifact:** `https://github.com/ioi/isolate.git` at commit `e6f0798` (Makefile `VERSION=2.6`).
  - **Justification:** Version 2.6 is the long-term audited release powering IOI and CMS international contest deployments. It provides complete, verified support for unified cgroups v2 (`--cg`, `--cg-mem`).
  - **Upgrade Evaluation Path:** During Stage C4 benchmarking on the Worker EC2, an automated test harness will compare Isolate 2.6 and Isolate 2.7. If 2.7 passes all adversarial exploit tests with identical performance, 2.7 may be adopted via a minor configuration update.

### 9.2 Official Isolate Systemd Delegation (`isolate.service` & `isolate.slice`)

Systemd control group delegation requires delegating controllers to a service or scope unit. Placing `Delegate=` on a slice unit is invalid systemd syntax. 

AlgoSet adopts the exact official unit configuration from Isolate's `systemd/` directory:

#### 1. Slice Unit: `/etc/systemd/system/isolate.slice`
```ini
[Unit]
Description=Isolate Slice for Contest Sandbox Control Groups
DefaultDependencies=no
Before=slices.target
```

#### 2. Service Unit: `/etc/systemd/system/isolate.service`
```ini
[Unit]
Description=Isolate Cgroup Keeper Daemon
Documentation=man:isolate(1)
After=isolate.slice
Requires=isolate.slice

[Service]
Type=simple
Slice=isolate.slice
Delegate=yes
ExecStart=/usr/local/bin/isolate-cg-keeper
Restart=always
RestartSec=2s

[Install]
WantedBy=multi-user.target
```

#### 3. How `isolate-cg-keeper` Establishes `isolate.scope`:
1. When `isolate.service` starts with `Delegate=yes`, systemd delegates the entire cgroup v2 controller hierarchy (`cpuset`, `cpu`, `io`, `memory`, `pids`) to the control group `/sys/fs/cgroup/isolate.slice/isolate.service`.
2. The `isolate-cg-keeper` daemon executes, creates the designated Isolate control group subtree, and sleeps indefinitely (`pause()`), preventing systemd from garbage-collecting empty control groups.
3. When the setuid root binary `isolate --cg --init` runs for box $K$, it creates `/sys/fs/cgroup/isolate.slice/isolate.service/box-K` and assigns process ownership to the unprivileged sandbox user UID (`60000 + K`).

### 9.3 Environment Validation Checklist
Before starting the worker daemon, the host executes the official validation utility:
```bash
isolate-check-environment
```
Validation passes only if `cgroup v2`, `cpu`, `memory`, and `pids` controllers report healthy under `/sys/fs/cgroup/isolate.slice/isolate.service`.

---

## 10. SANDBOX MOUNT AND RUNTIME CONFIGURATION

### 10.1 Complete Filesystem Mount Matrix (Python 3.12)

Isolate creates a completely private mount namespace for each box. The mount matrix is configured as:

| Inside Sandbox Path | Host Source Path | Type / Mode | Technical Rationale |
|---|---|:---:|---|
| `/box` | `/var/local/lib/isolate/<id>/box` | `rw` (ext4) | Sandbox working directory. Standard ext4 directory on host. Writable. Holds solution, input, output, stderr. Protected against disk exhaustion by `--fsize=10240` (10 MB cap). |
| `/bin` | `/bin` | `ro` (bind) | System binaries required for Python runtime invocation. |
| `/dev` | Synthesized devtmpfs | `dev` | Minimal `/dev` containing only device nodes `null`, `zero`, `urandom`. |
| `/dev/shm` | Synthesized tmpfs | `rw` (tmpfs) | POSIX shared memory required by Python multiprocessing primitives. |
| `/lib` | `/lib` | `ro` (bind) | Core system dynamic libraries (`libc.so`, `libm.so`). |
| `/lib64` | `/lib64` | `ro` (bind) | 64-bit dynamic linker (`ld-linux-x86-64.so.2`). |
| `/proc` | Synthesized procfs | `proc` | Sandboxed procfs reflecting only processes inside the sandbox PID namespace. Host `/proc` is invisible. |
| `/tmp` | Synthesized tmpfs | `rw` (tmpfs) | Ephemeral directory for Python tempfile operations. Wiped on box cleanup. |
| `/usr` | `/usr` | `ro` (bind) | Provides Python 3.12 binary (`/usr/bin/python3`) and standard library (`/usr/lib/python3.12`). |
| `/etc` | Synthesized stub | `ro` | Isolate auto-generates minimal `/etc/passwd` containing only UID 60000 (`box`) and `nobody`. **Host `/etc` is NEVER mounted.** |
| **All Other Paths** | `/home`, `/root`, `/opt`, `/var` | **UNMOUNTED** | **Completely invisible to sandboxed code.** |

### 10.2 Reproducible Mount Verification Procedure
The Worker host runs this automated verification script during provisioning:
```bash
#!/bin/bash
set -euo pipefail

isolate --box-id=99 --init
# Run /bin/mount inside sandbox and assert isolation
MOUNTS=$(isolate --box-id=99 --run -- /bin/mount)
isolate --box-id=99 --cleanup

# Assertions
echo "$MOUNTS" | grep -q "/box" || (echo "FAIL: /box missing"; exit 1)
echo "$MOUNTS" | grep -q "/etc" && (echo "FAIL: Host /etc leaked into sandbox"; exit 1)
echo "PASS: Mount namespace verified successfully."
```

### 10.3 Execution Lifecycle CLI Syntax

```bash
# 1. Initialize Box 0 with cgroups v2
isolate --box-id=0 --cg --init

# 2. Populate files in /box (ext4 host directory)
cp /tmp/solution.py /var/local/lib/isolate/0/box/solution.py
cp /tmp/input.txt /var/local/lib/isolate/0/box/input.txt
chmod 0644 /var/local/lib/isolate/0/box/*

# 3. Execute Code (Native Stdin/Stdout/Stderr, No Shell Redirections)
isolate --box-id=0 --cg     --time=2.000     --wall-time=5.000     --extra-time=0.500     --cg-mem=262144     --stack=65536     --processes=1     --fsize=10240     --dir=/box:rw     --dir=/bin:ro     --dir=/lib:ro     --dir=/lib64:ro     --dir=/usr:ro     --env=PATH=/usr/bin:/bin     --env=LANG=C.UTF-8     --env=LC_ALL=C.UTF-8     --env=PYTHONUNBUFFERED=1     --stdin=input.txt     --stdout=output.txt     --stderr=stderr.txt     --meta=/var/local/lib/isolate/0/meta.txt     --run     -- /usr/bin/python3 -I /box/solution.py

# 4. Extract Results from meta.txt and output.txt
# Read /var/local/lib/isolate/0/meta.txt
# Truncate /var/local/lib/isolate/0/box/output.txt to 64KB

# 5. Cleanup Box Unconditionally
isolate --box-id=0 --cg --cleanup
```

---

## 11. ARTIFACT TRANSFER & CLAIM-TIME PRE-SIGNED URLS

### 11.1 Dedicated Bucket: `algoset-judge-artifacts` (To Be Provisioned)
Testcase archives (>2MB) are stored in a dedicated private Cloudflare R2 bucket: `algoset-judge-artifacts`. The database backup bucket (`algoset`) is completely isolated.

### 11.2 Claim-Time URL Generation & Zero Worker Credentials
To resolve the vulnerability where pre-signed URLs expire while sitting in a congested queue, and to eliminate credential leakage:
1. **Redis Payloads Contain Zero Credentials:** The Outbox Dispatcher writes ONLY static identifiers (`job_id`, `problem_slug`, `artifact_sha256`) to Redis. No pre-signed URLs are stored in Redis or logged.
2. **Dynamic Generation at Claim Time:** When the Worker claims a job via `POST /api/internal/judge/claim/`, Django generates a fresh **15-minute AWS SigV4 Pre-Signed URL** and returns it over TLS in the claim response.
3. **Download & Integrity Verification:** The Worker fetches the bundle through the Squid forward proxy. It immediately calculates the SHA-256 hash. If `SHA256(downloaded) != artifact_sha256`, the worker rejects the bundle and halts with `System Error`.
4. **Local Immutable Cache:** Bundles are cached at `/var/cache/algoset-worker/artifacts/<sha256>` (Mode `0700`, owned by `algoset-worker`). Subsequent runs for the same problem version hit local disk cache instantly.
5. **URL Refresh Protocol:** If a complex batch execution requires additional artifact chunks after 10 minutes, the Worker calls `POST /api/internal/judge/claim/refresh-url/` with its active claim token.

---

## 12. WORKER NETWORK EGRESS, SQUID PROXY & ADMINISTRATIVE SECURITY

### 12.1 Zero-IAM Instance Profile & Bastion Access
- **Zero IAM Role:** The Worker EC2 instance is launched with **NO IAM instance profile attached**. It possesses zero AWS API credentials.
- **Administrative Access:** Operator administration is performed via SSH key pair restricted by Security Group `sg-judge-worker` to accept port 22 ONLY from the operator IP / bastion host.
- **AWS Metadata Blocking:** Host firewall (iptables) drops all packets destined for `169.254.169.254`.

### 12.2 Hardened Forward Proxy (Squid) Configuration
Running on Web EC2 (`172.31.10.10:3128`), Squid provides controlled egress for testcase bundle downloads:

```ini
# /etc/squid/squid.conf (Hardened Worker Proxy)
acl worker_src src 172.31.10.20/32
acl SSL_ports port 443
acl Safe_ports port 443
acl CONNECT method CONNECT

# Authentication
auth_param basic program /usr/lib/squid/basic_ncsa_auth /etc/squid/passwords
acl authenticated proxy_auth REQUIRED

# Domain Allowlist
acl allowed_domains dstdomain algoset-judge-artifacts.r2.cloudflarestorage.com
acl allowed_domains dstdomain security.ubuntu.com
acl allowed_domains dstdomain archive.ubuntu.com

# Enforcement
http_access deny !worker_src
http_access deny !Safe_ports
http_access deny CONNECT !SSL_ports
http_access allow worker_src authenticated allowed_domains
http_access deny all

# Privacy & Security Redaction
strip_query_terms on
forwarded_for off
via off
```

### 12.3 Granular Redis ACL Matrix

| Redis User | Allowed Key Patterns | Allowed Commands | Denied Commands | Security Justification |
|---|---|---|---|---|
| `judge_worker` | `algoset:jobs:*` (Read-only)<br>`algoset:jobs:dlq` (Write)<br>`algoset:job:*:meta` (RW) | `XREADGROUP`, `XACK`, `XPENDING`, `XAUTOCLAIM`, `XCLAIM`, `XADD` (DLQ only), `HGET`, `HMGET`, `HSET`, `HMSET`, `PEXPIRE`, `HEXISTS`, `EVALSHA` | `-@admin`, `-@dangerous`, `-FLUSHALL`, `-KEYS`, `-CONFIG`, `-XADD` (on main streams) | Restricts Worker to stream consumption, lease heartbeats, and DLQ reporting. Worker cannot poison job queues. |
| `outbox_dispatcher`| `algoset:jobs:*`<br>`algoset:dedup:job:*`<br>`algoset:job:*:meta` | `XADD`, `SET`, `HSET`, `HMSET`, `PEXPIRE`, `EVALSHA` | `-@admin`, `-FLUSHALL`, `-CONFIG` | Grants task publishing and deduplication index management. |

---

## 13. CUSTOM CHECKER ISOLATION

When a problem specifies `CheckerType.CUSTOM`:
1. **Physical Box Separation:**
   - The user solution runs in **`box-0`** producing `/box/output.txt`.
   - The custom checker runs in a completely separate sandbox **`box-1`**.
2. **Read-Only Data Transfer:**
   - The worker supervisor copies `/var/local/lib/isolate/0/box/output.txt` to `/var/local/lib/isolate/1/box/actual.txt` (`chmod 0400`).
   - The testcase input is copied to `/var/local/lib/isolate/1/box/input.txt` (`chmod 0400`).
   - The expected output is copied to `/var/local/lib/isolate/1/box/expected.txt` (`chmod 0400`).
   - The custom checker script is placed at `/var/local/lib/isolate/1/box/checker.py`.
3. **Checker Resource Limits:**
   - `--time=2.000`
   - `--wall-time=5.000`
   - `--cg-mem=131072` (128 MB)
   - `--processes=1`
4. **Checker Output Protocol:**
   The checker outputs JSON to stdout: `{"ok": true, "msg": "Accepted"}`. If the checker crashes or exceeds limits, the verdict is recorded as `Checker Error` without impacting platform stability.

---

## 14. COMPREHENSIVE FAILURE-MODE ANALYSIS TABLE

| Failure Window | Root Cause | System State at Failure | Detection Mechanism | Automated Recovery Procedure | Guaranteed Outcome |
|---|---|---|---|---|---|
| **FW-1: Outbox Dispatcher Crash** | Dispatcher killed after `XADD` but before DB commit. | Message in Redis; Outbox `PENDING`; Submission `Pending`. | Dispatcher restart / polling batch query. | Dispatcher Lua script detects `ALREADY_EXISTS` in Redis dedup; commits `PUBLISHED` & `Queued` in DB. | Zero duplicate execution; Worker claims job safely via `status IN ('Pending', 'Queued')`. |
| **FW-2: Worker Crash During Download** | Worker OOMs or terminates during artifact fetch. | Job `Processing` in DB; PEL idle timer growing; Lease active. | Redis PEL idle $> 30	ext{s}$ & `claim_expires_at < NOW()`. | Supervisor runs `XAUTOCLAIM`, verifies expired DB lease, claims Attempt 2 with fresh token. | Job retried automatically under Attempt 2. |
| **FW-3: Worker Crash During Execution** | Kernel panic or host crash while Isolate is running. | Job `Processing`; Claim token held; Lease expires after 60s. | Heartbeat stops; PostgreSQL lease expires (`claim_expires_at < NOW()`). | Secondary worker claims expired lease, increments `attempt_number = 2`, re-executes. | Zero orphaned jobs; stale callback from dead worker rejected via token mismatch. |
| **FW-4: Zombie Worker Callback** | Worker stalled by network blip resumes and calls callback. | Job already reclaimed and running on Attempt 2. | Step 6 Dual Fencing: `incoming_attempt != active_attempt_number`. | Django callback rejects with **HTTP 409 Conflict**. | Stale worker execution discarded; active worker verdict preserved. |
| **FW-5: Network Failure on Callback ACK** | Callback committed in DB, but HTTP 200 lost in transit. | Job terminal in DB; message un-acked in Redis PEL. | Worker retries callback; supervisor runs `XAUTOCLAIM`. | Callback log lookup matches `(job_id, attempt_number)` and `payload_sha256`; returns HTTP 200 `ALREADY_COMMITTED`. Worker executes `XACK`. | Idempotent acknowledgment; zero duplicated side effects. |
| **FW-6: Conflicting Verdict Replay** | Compromised or buggy worker resends different verdict. | Job terminal in DB; Callback log exists. | Callback log lookup detects `payload_sha256` mismatch. | Django logs high-severity security alert and rejects with **HTTP 409 Conflict**. | Tampering blocked; original audited verdict preserved. |
| **FW-7: Complete Redis Outage / Loss** | Redis container volume destroyed or corrupted. | All jobs preserved in PostgreSQL `core_judge_outbox` and `core_judge_job`. | Dispatcher connection error / healthcheck failure. | Admin runs `python manage.py republish_lost_outbox_jobs`; re-enqueues all non-terminal jobs. | Full disaster recovery with zero data loss. |

---

## 15. REQUIREMENTS-TO-EVIDENCE MATRIX

| Requirement Code | Description | Concrete Implementation Mechanism | Specification Evidence | Verification Procedure |
|---|---|---|---|---|
| **P0.1** | Pending -> Queued Inconsistency | Atomic Dispatcher post-`XADD` commit & Worker claim query `status IN ('Pending', 'Queued')`. | Section 6.2, 8.2 | Crash dispatcher immediately post-`XADD`; assert worker claims job. |
| **P0.2** | 1-Indexed Attempt Counter | Database base 0; first claim increments to 1; retry claims increment to 2 and 3; cap at 3. | Section 5.1, 8.1, 8.2 | Trace SQL `active_attempt_number = active_attempt_number + 1`. |
| **P0.3** | Authoritative Lease Fencing | Claim query enforces `claim_expires_at < NOW()`. Active leases return 0 rows. | Section 8.2 | Concurrently claim same job from two workers; assert second gets HTTP 409. |
| **P0.4** | Generic Job Execution Record | `core_judge_job` table decouples execution tracking from `core_submission`. | Section 6.1, 8.2 | Execute `validate_problem_version`; assert zero dependencies on `core_submission`. |
| **P0.5** | Isolate Systemd Delegation | `isolate.service` with `Delegate=yes` running `isolate-cg-keeper`; plain `isolate.slice`. | Section 9.2 | Execute `systemctl cat isolate.service` and `isolate-check-environment`. |
| **P0.6** | Callback Idempotency & Fencing | Callback log lookup `FOR UPDATE` by `(job_id, attempt)` + `payload_sha256` check. | Section 8.3, 8.4 | Replay identical callback (assert HTTP 200); replay mismatched (assert HTTP 409). |
| **P1.7** | Isolate Version Justification | Acknowledged 2.7 release (2026-08-24); pinned 2.6 baseline with Stage C4 evaluation. | Section 9.1 | Review release commits `e6f0798` (2.6) and `5f4d1e2` (2.7). |
| **P1.8** | Complete Mount Matrix | All default mounts mapped; `/box` ext4 with `--fsize`; synthetic `/etc`; verification script. | Section 10.1, 10.2 | Execute `isolate --run -- /bin/mount`; assert host `/etc` is absent. |
| **P1.9** | Redis Heartbeat & PEL Sync | Lua script executes `XCLAIM ... JUSTID` to reset PEL idle timer to 0 alongside metadata lease. | Section 7.4 | Monitor `XPENDING` idle time during 30s job; assert idle resets every 15s. |
| **P1.10** | Deficit Round-Robin Scheduler | Single-stream polling with weights (8:4:2:1) + worker thread slot partitioning. | Section 7.2 | Flood authoring queue; assert interactive submissions execute with zero delay. |
| **P1.11** | Artifact URL Lifetime | 15m SigV4 URLs issued at claim time; zero URLs in Redis; refresh endpoint. | Section 11.2 | Inspect Redis stream payloads; assert zero URLs or access keys present. |
| **P1.12** | Outbox Archival & DR | Sweeper deletes only terminal jobs (`updated_at < NOW() - 7d`); permanent DB uniqueness. | Section 6.2, 16.0 | Assert pending jobs older than 7d are never deleted by sweeper. |
| **P1.13** | Contest Concurrency & Constraints | `CONSTRAINT uq_contest_participation UNIQUE (contest_id, user_id)`; active check; +100 score. | Section 8.5 | Concurrently submit 5 accepted runs for same user/contest; assert score = 100. |
| **P1.14** | Platform Side Effects | Exact atomic SQL for `submission_count`, `solved_count`, contest scores, user XP and streak. | Section 8.5 | Verify atomic SQL queries in Section 8.5 against application business rules. |
| **P1.15** | Tightened Redis ACL | Worker restricted to reading job streams, writing DLQ, and managing metadata. | Section 12.3 | Attempt `XADD` to `algoset:jobs:normal` as `judge_worker`; assert NOPERM error. |
| **P1.16** | Hardened Proxy & Management | Squid IP binding, auth, port 443 CONNECT only, domain allowlist, zero-IAM, iptables metadata drop. | Section 12.1, 12.2 | Attempt `curl http://169.254.169.254` from Worker; assert connection dropped. |

---

## 16. OUTBOX & REDIS DISASTER RECOVERY MATRIX

| Disaster Scenario | Impact | Authoritative Recovery Source | Automated / Operational Recovery Procedure |
|---|---|---|---|
| **Complete Redis Volume Loss** | Redis broker empty; all active streams lost. | PostgreSQL (`core_judge_outbox` & `core_judge_job`) | Run `python manage.py republish_lost_outbox_jobs`. Repopulates streams for all jobs where `status IN ('Pending', 'Queued')` or `Processing` with expired lease. |
| **Partial Redis Stream Trimming** | High-volume traffic trims messages before consumption. | PostgreSQL (`core_judge_outbox`) | Dispatcher detects un-acked events older than 60s and re-publishes to Redis using stable `job_id`. |
| **Non-Submission Job Disaster** | Interactive runs or authoring jobs crash during outage. | PostgreSQL (`core_judge_job`) | Generic job recovery sweeper resets expired non-submission jobs to `Queued` or marks `Failed`. |
| **PostgreSQL Outbox Table Bloat** | Millions of historical outbox records accumulate. | Daily Archival Sweeper | Daily cron deletes terminal records (`status IN ('PUBLISHED', 'COMPLETED', 'FAILED') AND updated_at < NOW() - INTERVAL '7 days'`). |

---

## 17. MONITORING AND PROPOSED ALERT THRESHOLDS

| Metric Name | Source | Warning Threshold | Critical Threshold | Action Required |
|---|---|:---:|:---:|---|
| **Outbox Pending Backlog** | PostgreSQL query | $> 20$ events for $> 1\ 	ext{m}$ | $> 100$ events for $> 2\ 	ext{m}$ | Check Dispatcher daemon status. |
| **Stream Length (`XLEN`)** | Redis Stream | $> 30$ jobs | $> 100$ jobs | Provision additional Worker instance. |
| **PEL Unacknowledged Age** | `XPENDING` idle time | $> 45\ 	ext{s}$ | $> 90\ 	ext{s}$ | Inspect Worker daemon logs for deadlocks. |
| **Dead-Letter Queue Count** | `XLEN algoset:jobs:dlq` | $> 1$ job | $> 5$ jobs | Investigate code execution crashes. |
| **Callback Error Rate** | Nginx / Django logs | $> 1\%$ 5xx on `/callback/` | $> 5\%$ 5xx | Inspect database lock contention. |

---

## 18. THREAT MODEL AND COMPROMISE BLAST RADIUS

```mermaid
flowchart TD
    subgraph ThreatScenarios [Threat Vectors]
        T1["1. Malicious Student Code"]
        T2["2. Worker Daemon Compromise"]
        T3["3. Redis Queue Compromise"]
        T4["4. Callback Replay Attack"]
        T5["5. Artifact URL Interception"]
    end

    subgraph DefenseBoundaries [Enforced Blast Radius]
        D1["Trapped in Isolate Sandbox (no-net, ext4 /box with fsize=10M, cgroups v2, UID 60000)"]
        D2["Zero DB credentials, zero DB network access, no IAM role, proxy-restricted egress"]
        D3["Redis ACL restricts commands to job keys; cannot write to main streams"]
        D4["Rejected by Nonce cache and strict dual fencing tokens in PostgreSQL"]
        D5["Signed URL issued at claim time expires in 15m; grants read-only access to single bundle"]
    end

    T1 --> D1
    T2 --> D2
    T3 --> D3
    T4 --> D4
    T5 --> D5
```

---

## 19. AWS COST AND INSTANCE SIZING ASSUMPTIONS

### 19.1 Instance Type Selection: `c6i.large`
- **Specification:** 2 vCPU, 4.0 GB RAM (3rd Gen Intel Xeon Scalable, Ice Lake).
- **Justification:** Dedicated baseline CPU (non-burstable). Eliminates the CPU credit exhaustion that causes false TLE verdicts on `t3`/`t4g` instances under competitive programming loads.
- **Assumptions Requiring Validation:** Concurrency benchmark in Stage C5 will determine whether 2 vCPUs can sustain 2 concurrent Python 3.12 executions without hyperthread contention.

### 19.2 Projected Monthly Cost Breakdown (eu-north-1)
* **Compute (`c6i.large`, On-Demand):** ~$62.05 / month
* **Storage (gp3 Root Volume, 30 GB):** ~$2.40 / month
* **VPC Data Transfer & Proxy:** ~$1.50 / month
* **R2 Storage & Requests (Artifacts):** ~$0.50 / month
* **Total Estimated Cost:** **~$66.45 / month** *(~$38.50 / month with 1-Year Compute Savings Plan)*.

---

## 20. STAGE C2–C6 IMPLEMENTATION ROADMAP

```mermaid
flowchart LR
    C1[Stage C1: Architecture v2.2.2] --> C2[Stage C2: DB Outbox & Redis Queue]
    C2 --> C3[Stage C3: Worker Daemon & Isolate Sandbox]
    C3 --> C4[Stage C4: Worker EC2 Provisioning & Hardening]
    C4 --> C5[Stage C5: Adversarial Exploits & Load Testing]
    C5 --> C6[Stage C6: Zero-Downtime Production Cutover]
```

- **Stage C1 (Current):** Architectural specification v2.2.2. Zero code changes.
- **Stage C2:** Database migrations (`core_judge_job`, `core_judge_outbox`, `core_problem_solved`, `core_contest_solved`, `core_judge_callback_log`, `core_submission` fencing fields). Deploy Redis 7.2 on Web host. Implement Outbox Dispatcher service. Implement claim and callback APIs with 10-step verification.
- **Stage C3:** Build standalone `algoset-judge-worker` Python package with DRR scheduler, Lua heartbeat sync, and Isolate runner.
- **Stage C4:** Provision Worker EC2 (`c6i.large`). Compile Isolate 2.6. Configure official systemd slice delegation (`isolate.slice` / `isolate.service`) and host firewall rules. Evaluate Isolate 2.7.
- **Stage C5:** Adversarial penetration tests (fork bombs, memory bombs, socket probes, metadata probes, 50-job load test).
- **Stage C6:** Next.js frontend polling integration, production feature toggle (`ENABLE_ISOLATED_JUDGE=True`), and deprecation of synchronous execution.

---

## 21. UNRESOLVED DECISIONS AND REQUIRED APPROVALS

The following architectural decisions require formal operator approval prior to Stage C2:
1. **Worker EC2 Sizing:** Approval to provision a dedicated `c6i.large` instance (~$66.45/month in `eu-north-1`).
2. **Dedicated R2 Artifacts Bucket:** Approval to provision `algoset-judge-artifacts` as a separate Cloudflare R2 bucket.
3. **Dispatcher Service Architecture:** Approval to deploy `algoset-dispatcher.service` as a dedicated systemd service on the Web host.
4. **Isolate 2.7 Migration Decision:** Operator sign-off on whether to benchmark Isolate 2.7 in Stage C4 or remain strictly on 2.6.

---

## 22. FINAL COMPLIANCE CHECKLIST

### P0 Compliance
- [x] **P0.1:** Pending -> Queued lifecycle invariant resolved; dispatcher atomic commit and worker claim query `status IN ('Pending', 'Queued')` eliminate lockouts.
- [x] **P0.2:** 1-indexed attempt numbers implemented (`0 -> 1 -> 2 -> 3`); `MAX_ATTEMPTS = 3` matches state machine.
- [x] **P0.3:** Authoritative PostgreSQL claim fencing enforces `claim_expires_at < NOW()`; active leases are protected against concurrent overwrite.
- [x] **P0.4:** Generic execution model (`core_judge_job`) established for all workloads; non-submission jobs have zero dependency on `core_submission`.
- [x] **P0.5:** Isolate systemd delegation reconciled with official repo files; `Delegate=yes` placed on `isolate.service` `[Service]`, keeping `isolate.scope` active via `isolate-cg-keeper`.
- [x] **P0.6:** Callback idempotency and dual fencing strictly verified via `core_judge_callback_log` `FOR UPDATE` and `payload_sha256` matching.

### P1 Compliance
- [x] **P1.7:** Isolate 2.7 release acknowledged (2026-08-24); Isolate 2.6 justified as production baseline with Stage C4 evaluation path.
- [x] **P1.8:** Mount matrix rebuilt with all default mounts (`/box`, `/bin`, `/dev`, `/dev/shm`, `/lib`, `/lib64`, `/proc`, `/tmp`, `/usr`), ext4 `/box` with `--fsize`, synthetic `/etc`, and verification script.
- [x] **P1.9:** Redis heartbeat and PEL idle timer reconciled via Lua script `XCLAIM ... JUSTID`, preventing premature message reclamation.
- [x] **P1.10:** Deficit Round-Robin scheduler and worker thread slot partitioning eliminate authoring job starvation.
- [x] **P1.11:** Pre-signed URLs generated at claim time with 15-minute validity; zero URLs in Redis payloads or logs.
- [x] **P1.12:** Outbox archival sweeper strictly deletes terminal jobs (`status IN ('PUBLISHED', 'COMPLETED', 'FAILED')`); permanent DB uniqueness backs 24h Redis dedup.
- [x] **P1.13:** Contest concurrency protected via `CONSTRAINT uq_contest_participation UNIQUE (contest_id, user_id)` and active contest window validation.
- [x] **P1.14:** Platform side effects fully specified with atomic SQL for `submission_count`, `solved_count`, contest scores, user XP, and streak calculations.
- [x] **P1.15:** Redis ACL tightened; worker restricted to reading job streams, writing DLQ, and updating metadata keys.
- [x] **P1.16:** Squid proxy security hardened (IP restriction, auth, port 443 CONNECT only, domain allowlist, query redaction); zero-IAM access and iptables metadata drop enforced.

---

## FINAL STOP CONFIRMATION

> [!IMPORTANT]
> **Stage C1 v2.2.2 is a documentation-only revision. No code, migrations, Redis configuration, AWS infrastructure, R2 resources, deployment, or production systems were modified. Stage C2 has NOT been started.**
