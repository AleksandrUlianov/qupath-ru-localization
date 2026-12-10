# Automated block translation — architecture and process

Context: qupath-ru-localization
Version: 0.1
Status: Architecture description; Owner-confirmed iteration and acceptance policy; implementation design pending.
Baseline: d97ce268f4bba165ca395b88dcc816ed5031d720

## 1. Purpose and scope

Automate the repetitive handoffs demonstrated by pilot QP-TR-001 (B01), while retaining Owner control of each block. Apply the same process to initial localization and future release deltas. The pilot established independent translation and review, pinned revisions, occurrence-level terminology traceability and explicit acceptance. Its closure record is reviews/QP-TR-001-closure.md. Methodology changes made during the pilot are not routine translation iterations.

This document does not activate automation, supersede AGENTS.md, authorize new execution platforms, or alter active assignments. Browser ChatGPT and human-mediated dispatch remain the current operating model until an implementation is approved. Existing translator/reviewer prompts and docs/terminology-traceability.md remain authoritative.

## 2. Owner-confirmed control policy

- Each block requires explicit Owner authorization to start its translation cycle.
- An autonomous cycle contains at most five iterations. The initial translation is iteration 1; at most four subsequent correction iterations are allowed within that cycle.
- An iteration comprises translation or correction, deterministic validation, independent semantic/terminology review if validation passes, and finding disposition. A failed technical validation consumes the iteration; semantic review may be skipped until technical validity is restored.
- Stop early on convergence. Convergence requires technical PASS, independent review PASS on the same candidate, no unresolved blocking findings and compliance with approved terminology and Owner decisions.
- If convergence is not achieved by the end of iteration 5, stop autonomous execution. The translation is NOT accepted. Transition to AWAITING_OWNER_DECISION and provide the latest candidate, evidence, remaining findings and questions to Owner.
- After discussion, clarification and explicit Owner authorization, a new cycle may start with a fresh budget of up to five iterations. Retain the latest candidate, all history and binding Owner decisions. Increment cycle number and reset iteration counter. No automatic restart.
- There is no fixed overall number of Owner-authorized cycles. Each autonomous cycle is independently bounded.
- Even convergence does not constitute acceptance. Owner must inspect and explicitly approve the exact reviewed candidate. Only then may authorized publication and closure proceed.
- Owner may return a converged candidate for revision; this invalidates its readiness for acceptance and requires a newly authorized cycle and renewed checks. An Owner-approved deferred terminology issue may remain open and non-blocking under the existing traceability contract; agents cannot grant such a waiver themselves.

## 3. Responsibilities

| Role | Responsibility |
|---|---|
| Owner | Start/restart authorization, exception and terminology decisions, final acceptance |
| Lead Orchestrator | Methodology, assignment preparation, escalation, scope and decision enforcement, closure coordination |
| Execution orchestrator | Proposed deterministic state machine, dispatch, bounded loops, persistence, evidence collection and publication guards |
| Translator | Assigned block only; translation, corrections, terminology index, self-validation |
| Validator | Proposed deterministic checks; no semantic approval |
| Independent Reviewer | Independent semantic, linguistic and terminology review; reconstruct index coverage; read-only findings and recommendation |

Translator and Reviewer use isolated execution contexts. Reviewer receives pinned source, candidate, dictionaries, contract and relevant Owner decisions, not Translator's private reasoning. Review findings are evidence, not Owner approval.

## 4. Workflow and state transitions

Proposed implementation states:

| From | Event / guard | To |
|---|---|---|
| PENDING | Assignment prepared | AWAITING_START_APPROVAL |
| AWAITING_START_APPROVAL | Explicit Owner start | TRANSLATING (cycle 1, iteration 1) |
| TRANSLATING | Candidate produced | VALIDATING |
| VALIDATING | PASS | REVIEWING |
| VALIDATING / REVIEWING | Correctable failure; budget remains; no escalation required | REVISING |
| REVISING | Next iteration reserved | TRANSLATING |
| REVIEWING | Convergence on current candidate | AWAITING_OWNER_APPROVAL |
| VALIDATING / REVIEWING | Nonconvergence at iteration 5, or earlier mandatory escalation | AWAITING_OWNER_DECISION |
| AWAITING_OWNER_DECISION | Clarification recorded and Owner restart authorized | TRANSLATING (next cycle, iteration 1) |
| AWAITING_OWNER_APPROVAL | Owner requests changes | AWAITING_OWNER_DECISION |
| AWAITING_OWNER_APPROVAL | Owner approves exact candidate | APPROVED_PENDING_PUBLICATION |
| APPROVED_PENDING_PUBLICATION | Authorized publication verified | ACCEPTED |

BLOCKED denotes missing prerequisites or recoverable operational failures; FAILED denotes an unrecoverable execution failure, not semantic rejection. Neither permits acceptance. Recovery must preserve cycle/iteration counters and evidence. No transition from exhausted budget directly to ACCEPTED.

## 5. Validation and review

Deterministic validator should check Java Properties parsing (including continuation and escaping), exact ordered keys, duplicates, separators, comments and structure, placeholders and protected markup, required values, CSV schema/quoting, unique occurrence keys, contiguous ordinals, glossary blob identity, issue referential integrity and authorized Git diff. Use a Java-compatible parser or tested equivalent; do not claim a validator exists yet. Checks must distinguish actual syntax from translatable content.

Reviewer checks semantic equivalence, natural Russian, professional context, dictionary compliance, complete independent occurrence reconstruction, actual source/target fragments and status evidence. Both PASS results must bind to the same immutable candidate and input revisions. Any candidate or relevant input change invalidates prior PASS evidence unless equivalence is explicitly verified under an approved policy.

Proposed finding routing: AUTO_FIX for safe deterministic repairs; TRANSLATOR_REVISION for semantic or linguistic corrections; OWNER_DECISION for unresolved professional conflicts, glossary or policy changes and other decisions outside agent authority. Any repair changing a candidate must be revalidated and reviewed within the iteration budget. Stable finding IDs, affected keys, severity, evidence, disposition and history support stagnation and oscillation detection. Early escalation on repeated contradictions or no progress is recommended; exact detection thresholds remain implementation decisions. Mandatory Owner decisions cannot be bypassed by remaining iteration budget.

## 6. Persistence and execution safeguards (proposed)

Use machine-readable per-block state alongside human-readable PROJECT_STATE.md and block registry. A future schema should include task/block ID, upstream/source revisions, dictionary commits and blob identities, prompt/contract revisions, candidate commit, cycle and iteration numbers, phase, validation/review evidence, findings, Owner decisions, timestamps and publication status. Preserve immutable per-iteration reports and decision history. Record explicit authorization with scope and candidate identity where applicable.

Use atomic state transitions, optimistic concurrency or an equivalent lease, idempotent dispatch and publication, and durable checkpoints. Prevent parallel active runs for the same block. Infrastructure retries may resume the same iteration only if no new candidate is produced; they must be bounded separately and must not reset the semantic iteration budget. On ambiguous completion, reconcile persisted evidence before retrying. Never infer approval from silence, elapsed time or a Reviewer recommendation.

## 7. Candidate isolation and publication (proposed)

Use a dedicated working branch per block/run, with intermediate candidates and review evidence retained. Keep main restricted to accepted translations once the new policy is implemented. Prepare a pull request for the exact reviewed candidate; final Owner approval must bind to its commit and relevant input revisions. Recheck scope and stale inputs before merge; if changed, invalidate approval/readiness and obtain renewed review/approval as appropriate. Verify publication, update registry and project state, and close tasks only after success. Publication failure leaves APPROVED_PENDING_PUBLICATION, not ACCEPTED.

This is a proposed change from the pilot's direct-main publication practice. Existing assignment QP-TR-002 and current repository permissions remain unchanged until migration is explicitly approved. Upstream QuPath submission is a separate Owner-authorized operation.

## 8. Owner interaction

Normal path: (1) approve start; (2) inspect final package and approve or return for revision. Exceptions: discuss unresolved findings or exhausted cycles, record clarifications and explicitly authorize restart if desired.

Final package includes block/task ID, exact candidate revision, side-by-side EN/RU values, terminology index, deterministic and independent review results, iteration/cycle history, resolved and open findings, deferred issues, proposed publication diff and recommendation. Nonconverged package clearly states NOT ACCEPTED, lists remaining blockers and requests decisions rather than approval. Owner may defer or stop work without accepting it.

## 9. Implementation roadmap (proposed)

1. Define machine-readable assignments, state, findings, review and decision schemas.
2. Implement and test deterministic validator against B01 and negative fixtures.
3. Implement bounded dispatch/review/correction loop with independent contexts and recovery.
4. Implement Owner approval interface, isolated candidate publication and verified closure.
5. Validate end-to-end on a selected block, including fifth-iteration failure, explicit restart, early PASS, stale approval, interruption/recovery and unauthorized changes.

Execution platform remains undecided. Browser ChatGPT alone has no confirmed automatic independent-chat dispatch capability in the current setup. n8n plus LLM API is an alternative requiring explicit approval of the platform change, credentials, execution environment and cost. No runtime, scripts, schemas, branch protection or automated dispatch are created by this document.

## 10. Acceptance invariants

A block may reach ACCEPTED only if deterministic validation PASS, independent review PASS, no unresolved blocking findings, explicit Owner acceptance of the same candidate and verified authorized publication all hold. Iteration count is never evidence of quality or acceptance. Exhaustion without convergence always requires Owner discussion before any further autonomous cycle. Existing approved terminology and deferred issues remain governed by the normative traceability contract.
