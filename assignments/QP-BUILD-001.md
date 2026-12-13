# QP-BUILD-001 — Deterministic assembly and integral static validation assignment

**Status:** PREPARED — READY_FOR_OWNER_DISPATCH (not executed).
**Context:** `qupath-ru-localization`.
**Role:** Assembly / Validation Implementer (separate task role operating under Lead Orchestrator coordination).
**Baseline:** Resolve the enclosing assignment publication commit from `main`; it must have sole parent `2c5a8f7888f49d22417c0f1aa2dea1649c40e4f5`. Refresh HEAD and verify unchanged approved blocks before any write.
**QuPath:** v0.7.1, pinned upstream commit `e0df3f61c833a728e72a79d388251fcbb2c9a0be`; canonical upstream English source blob `34cdde097af66e4f44b72d86c2442dde48e60708`.
**Approved translation:** all 894 unique keys across 24 block files in `blocks/ru/` in registry `blocks/README.md`; all B01–B21 accepted; last administrative B21 report `reviews/QP-RV-021-ADMIN.md` at `2c5a8f7888f49d22417c0f1aa2dea1649c40e4f5`, blob `ce4be574288d7c7127f8f5d493337c3c3ab23409`, PASS/CLOSE 5/5. Professional and UI dictionaries as currently Owner-approved; do not modify approved translations or terminology.

## Objective

Produce a deterministic, reproducible **candidate** assembled Russian Java-properties localization file from the exact 24 approved Russian blocks, preserving the original 1083 physical line positions and entire source structure; validate aggregate integrity and report any defects without modifying translations.

## Required input and independent checks

1. Read `AGENTS.md`, `PROJECT_STATE.md`, `docs/orchestrator-handoff.md`, `blocks/README.md`, `docs/browser-execution.md`, applicable governance, and every EN/RU block. Verify the canonical registry ordering and exact 24 English and 24 Russian files.
2. Concatenate the complete **raw UTF-8 bytes** of all 24 `blocks/ru/<basename>.properties` in exact registry order, **without inserted separators, newline normalization, header or BOM**. Verify boundaries and terminal LF. Do not join parsed property values; preserve physical continuations and literal escape sequences.
3. Reconstruct English by concatenating `blocks/en/` in the same order and compute a Git blob SHA using Git's exact `blob <length>\0` preimage. It must equal `34cdde097af66e4f44b72d86c2442dde48e60708`; otherwise **BLOCKED** and do not publish assembled Russian candidate.
4. Verify 1083 physical lines in assembled RU and EN, 894 unique ordered property keys, no missing/extra/duplicate keys, exact key order, source comment/blank-line positions, matching structural continuation topology, source placeholders and protected escapes/identifiers, and original ` = ` separator conventions. Distinguish escaped `\\n` from physical continuation and from a literal newline in a logical value; pay special attention to B18 and B21 warning `sameImageWarning` with inherited `!/\\` suffix.
5. Check every approved normative term-usage CSV: 11 fields, unique occurrence identities, approved `usage_status` where required, glossary blob provenance, and correspondence to actual source and translated fragments. Summarize total records checked and statuses. Do not silently rewrite CSV or infer approvals.
6. If Java runtime is available, execute `java.util.Properties.load` for both assembled EN and RU through a documented, repeatable test, report actual parsed 894 keys, logical values, replacement/escape behavior, and any exceptions. **Do not claim runtime PASS if not actually run.** Separate tests of Java parsing from actual QuPath GUI display and behavioral integration; GUI testing remains NOT RUN unless explicitly executed.
7. For reproducibility include a small root-level build script with standard Python 3 only, deterministic CLI behavior, `--check` support, explicit input/output paths and nonzero failure exit codes; no external dependencies. Confirm running it twice yields identical assembled output hash and no modifications to approved inputs.
8. Record report provenance: exact input commit/tree and individual file SHA identities, assembled candidate SHA-256 and Git blob hash, validation status per category, evidence of executed checks, limitations, and explicit release-readiness recommendation restricted to assembly validation.

## Candidate output boundaries

**Prepared paths; publication permitted only after Owner has explicitly approved this assignment's implementation and exact write scope.** Proposed new files:
- `build_localization.py` (root reproducible script);
- `dist/qupath-gui-strings_ru.properties` (assembled candidate, not an upstream-ready release);
- `reports/QP-BUILD-001.md` (immutable English build and validation evidence).

Do not edit any existing English/Russian blocks, CSV, dictionaries, issue register, old reports, state, registry or governance. Any discovered defect must be escalated to Lead Orchestrator before correction, not silently fixed. Publish only authorized files in one checked non-force commit, with exact diff and SHA evidence, then provide concise Russian handoff. No tag, release, upstream PR/submission or final release-ready claim. GUI checks and integration remain separate gates.

## Dispatch and approval gate

This assignment is **prepared**, not an execution authorization. The Owner must approve QP-BUILD-001 scope and dispatch before an Implementer creates the three output files. Lead Orchestrator may adjust the draft assignment with Owner approval if needed.
