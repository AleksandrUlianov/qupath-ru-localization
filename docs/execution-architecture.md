# Execution architecture — QP-AUTO-001

Status: DEFERRED — external infrastructure declined by Owner; historical design retained, not an active implementation plan.
Current approach: docs/browser-execution.md.
Baseline: c8542597dcd1c9921b3e08cc53207089710cd36a
Parent policy: docs/automated-block-translation.md.
Current AGENTS.md browser-only rule remains effective until Owner approves migration.

## 1. Architecture decision

Recommended reference deployment: n8n as deterministic workflow coordinator, PostgreSQL as durable execution ledger, a small Python worker for validation and Git publication, OpenAI API through an isolated model adapter for Translator and Reviewer. Owner and Lead Orchestrator retain browser ChatGPT for consultation; an authenticated approval web interface provides durable decisions. GitHub is the authoritative artifact repository, not the live transaction database. No Codex required. This stack is a proposal, not a claim of available credentials or installed infrastructure. An alternative runtime may implement the same contracts.

Use one active run per block and release. Start sequentially, with no automatic start of the next block. No autonomous LLM controls workflow transitions, iteration budget, credentials or Git writes.

## 2. Components and trust boundaries

| Component | Input | Output / responsibility |
|---|---|---|
| Owner approval gateway | authenticated Owner decision | durable decision event bound to run, state version and candidate/input digest |
| Coordinator | commands and worker results | transactional state transition, job scheduling, outbox |
| Artifact resolver | pinned Git commit and paths | verified immutable input manifest and bytes |
| Translator adapter | source, dictionaries, contract, previous candidate and findings | candidate properties and CSV, uncertainty report |
| Validator worker | immutable candidate and manifest | deterministic report |
| Reviewer adapter | source, candidate, dictionaries, contract and binding decisions | independent structured findings and verdict |
| Finding router | validated reports | deterministic route; unknown/conflicting disposition escalates |
| Git publisher | approved manifest and scope | candidate commits, PR, guarded merge and verification |
| Ledger / outbox | state, events, job leases | recovery, audit and notification |
| Owner package builder | immutable evidence | EN/RU comparison, index, findings, decision request |

LLM calls have no Git or database credentials, no write tools and no authority to approve. Treat source, glossary and model output as data; validate paths and structured responses. Separate fresh Translator and Reviewer contexts; reviewer reconstructs occurrences before comparing index. No private reasoning transfer. Record model identifier, prompt revision, request ID, token usage and output hash, not hidden reasoning. Secrets reside in runtime secret store; redact logs. Git service identity restricted to project repository; upstream submission excluded.

## 3. Runtime sequence

1. Prepare assignment and immutable manifest: release, block, expected keys, source/dictionary/prompt/contract/issue register commit and blob identities, output paths, applicable decisions, base main commit. Verify source and dictionaries. Create run in AWAITING_START_APPROVAL; do not dispatch.
2. Owner authorizes start for manifest digest. In one transaction record decision, reserve cycle 1 iteration 1, enqueue translator job. Worker obtains lease/fencing token.
3. Translator returns structured output. Persist raw output and candidate pair in isolated branch; commit both files atomically. Record exact candidate commit and content hashes. Invalid output is a failed iteration, not an unbounded retry.
4. Validator checks candidate and allowed diff. On PASS enqueue independent reviewer; on FAIL route findings without semantic review.
5. Reviewer returns verdict and findings bound to candidate and manifest. Validate schema, references and scope. Coordinator, not model, evaluates convergence.
6. If PASS and no unresolved blocking or mandatory Owner decisions, freeze candidate and prepare final package; enter AWAITING_OWNER_APPROVAL. Otherwise route correctable findings to next iteration only if iteration < 5. A repair always creates a new candidate iteration. At iteration 5 without convergence, or earlier mandatory escalation, enter AWAITING_OWNER_DECISION. No sixth iteration.
7. Owner clarification is persisted. If input revisions change, create new manifest, invalidate prior evidence and retain history. Explicit restart authorization reserves next cycle iteration 1 using latest candidate as baseline. No implicit restart. Owner may defer/cancel.
8. Owner final approval binds exact candidate and manifest. If usage statuses need promotion under the traceability contract, record contextual decisions explicitly and create a new candidate; validate/review it and obtain final approval of that exact candidate. Do not silently mutate reviewed CSV after approval.
9. Publisher checks authorization, manifest freshness, branch head and permitted paths, then creates/merges PR under approved repository policy. Record verified merged tree and closure evidence. Only after verified publication and project registry/state update enter ACCEPTED. On publication failure retain APPROVED_PENDING_PUBLICATION and reconcile; never retranslate automatically.
10. Notify Owner. Next block remains pending until explicitly authorized.

## 4. Workflow decomposition

- WF-01 Prepare: manual authenticated command, resolve manifest, create run and approval request.
- WF-02 Decision: authenticated POST, validate decision scope and optimistic state version, transactionally enqueue next action.
- WF-03 Execute step: poll durable outbox, claim job with lease, call adapter/worker, persist result, invoke transition function.
- WF-04 Reconcile: scheduled recovery of expired leases, ambiguous API/Git results, missing notifications; no new semantic iteration without state guard.
- WF-05 Publish: only approved candidate, guarded PR/merge, verify content and closure metadata.
- WF-06 Notify: durable outbox delivery of start, exception, final approval and closure messages; notifications do not authorize transitions.

n8n executions are disposable. Do not use a long-running Wait node or chat memory as sole state. Database transaction function is the only writer of authoritative phase/counters. Workers return results with run ID, cycle, iteration, manifest digest, job ID and fencing token; reject stale results.

## 5. Persistence model

PostgreSQL logical tables:
- runs(run_id PK, release, block_id, task_id, phase, state_version, cycle, iteration, manifest_digest, candidate_commit, active, created_at, updated_at); unique active release/block.
- manifests(digest PK, canonical_json, created_at); immutable, canonical JSON digest SHA-256.
- iterations(run_id, cycle, iteration PK composite, manifest_digest, candidate_commit, candidate_hashes, validation_report_id, review_report_id, outcome).
- findings(run_id, finding_id, first_cycle, first_iteration, key, category, severity, status, evidence); append-only finding_events preserve changes.
- decisions(decision_id PK, run_id, actor_id, kind, expected_state_version, manifest_digest, candidate_commit nullable, clarification, created_at); immutable.
- jobs(job_id PK, idempotency_key UNIQUE, run_id, cycle, iteration, step, lease_until, fence, attempts, status).
- events(event_id PK, run_id, state_version, type, payload, created_at); append-only.
- outbox(event_id, destination, status, attempts); transactional delivery.
- publications(run_id, approved_candidate, pr_id, merge_commit, verified_tree, closure_commit, status).

Artifacts and full reports stored in Git working branch or immutable object storage with digest and durable Git closure reference. Git main stores accepted localization and closure history; runtime DB is authoritative for active run state. PROJECT_STATE.md is a recovery summary, not a competing runtime state store. Backup DB and artifact store; test restore.

## 6. State and retry invariants

Use parent policy states plus CANCELLED/DEFERRED as nonaccepted terminal or paused states. Atomic compare-and-swap on state_version; reserve iteration before dispatch. A cycle budget is 5 including initial candidate; technical validation failure consumes it. Infrastructure retry only for same job and same logical candidate; proposed maximum 3 attempts with backoff, then BLOCKED. If output may already exist, reconcile before retry. Fencing prevents expired workers committing results. No progress/oscillation heuristic may approve; proposed early escalation on repeated identical unresolved finding set across two completed iterations or repeated candidate hash with blocking findings. Owner decisions take precedence over heuristics. No automatic restart.

## 7. Publication and security

Proposed branch translation/<release>/<block>/<run-id>. Only publisher can write candidate pair and scoped evidence. Main protection requires reviewed PR and service checks; Owner approval is recorded by gateway, not inferred from PR comments. Verify base changes do not affect pinned inputs or target paths; otherwise pause and re-review. Merge with exact head guard, reconcile ambiguous merge by PR and tree identity. Update closure metadata via guarded commit or include in publication transaction design; do not claim atomicity across Git and DB. Recovery reconciles merge and closure before ACCEPTED. No force pushes. Preserve B01 and legacy history. Before migrating B02, verify whether manual translator already started; do not run concurrently or silently revoke existing authorization.

## 8. Owner interface and API contract

Proposed authenticated endpoints: POST /runs/prepare, GET /runs/{id}, GET /runs/{id}/package, POST /runs/{id}/decisions. Decision types START, CLARIFY, RESTART, ACCEPT, REVISE, DEFER, CANCEL. START/RESTART require manifest digest; ACCEPT requires exact candidate commit and manifest digest; all require expected state version and unique decision ID. Reject stale/duplicate conflicting decisions; replay identical decision idempotently. Owner identity verified server-side, not supplied by LLM or trusted from arbitrary chat text. Package displays exact EN/RU, CSV, validation/review reports, finding history, open issues, iteration budget and publication diff. Browser chat may advise but cannot impersonate gateway approval.

## 9. Validation strategy

Python worker with tested Java Properties parser/equivalent; compare ordered logical keys and physical structural tokens, escape/placeholder/markup signatures, duplicate detection and CSV contract. Verify exact glossary blob and issue references. Semantic coverage stays Reviewer responsibility. Test fixtures from B01, B02 and synthetic invalid cases. Reports include check IDs, expected/actual, affected keys, verdict and candidate identity. Never treat parser success as semantic PASS.

## 10. Delivery plan and gates

AUTO-01 contracts and state transition implementation with unit tests; AUTO-02 validator and negative fixtures; AUTO-03 model adapters and workflow execution with fake workers; AUTO-04 authenticated approvals and Git publisher; AUTO-05 end-to-end sandbox trial and recovery tests; AUTO-06 Owner acceptance and migration. No production dispatch until Owner approves stack, hosting, credentials/cost limits, publication policy and migration. Test cases: early PASS, five FAIL then pause, restart after clarification, stale approval, duplicate commands, expired worker, crash before/after Git write, invalid model response, scope violation, deferred issue, cancellation, unchanged B01. Acceptance requires all critical invariants demonstrated. Implementation not started.

## 11. Open decisions

D1 execution stack and hosting (recommended n8n/PostgreSQL/Python/OpenAI API); D2 Owner authentication and approval UI; D3 API model selection, token/cost caps and secret provisioning; D4 branch protection and publication identity; D5 migration block and manual assignment reconciliation; D6 contextual usage approval workflow and whether status promotion requires a separate iteration; D7 artifact storage/retention and backup. These require Owner review before implementation or activation.
