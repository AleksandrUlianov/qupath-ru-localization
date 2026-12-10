# Browser-only execution approach

Owner selected browser ChatGPT and GitHub, accepting human-mediated handoffs when automatic independent agent dispatch is unavailable. No external orchestration, database, paid API or deployed worker is required. The external architecture QP-AUTO-001 is deferred, retained for historical reference.

Lead Orchestrator prepares pinned assignments and coordinates the cycle. Owner authorizes start, forwards short dispatch messages between chats as necessary, resolves exceptions and accepts the final reviewed candidate. Translator and Reviewer remain separate sessions. Git is the durable source of artifacts and project state. Use in-chat code execution for deterministic checks when available; otherwise report verification limitations, never claim an unperformed check.

Proposed lightweight improvement: persist review reports and correction assignments in Git under reviews/ and assignments/ with task ID, cycle, iteration, exact candidate revision, findings and verdict. Owner relays only task/report path and revision, not full content. Reviewer remains read-only unless separately authorized to publish a report; LO may persist supplied findings under existing publication authorization. Record cycle/iteration and next action in PROJECT_STATE.md at material transitions. No automatic cross-chat dispatch is assumed.

Apply docs/automated-block-translation.md five-iteration policy to the human-mediated cycle: initial candidate counts as iteration 1, stop on PASS or mandatory escalation, no sixth iteration, no acceptance on exhaustion, explicit Owner restart after clarification, final Owner acceptance after successful checks. Manual relay is not a new substantive approval requirement. Existing B02 assignment and publication rules remain unchanged; branch migration and report-write permissions require explicit decisions before use.

Next: reconcile QP-TR-002 status and continue translation. No external implementation tasks are active.
