# Project State

Context ID: qupath-ru-localization
Stage: Initial localization — B01–B03 accepted; B04 C01-I03 READY_FOR_REVIEW, limited independent review assigned
Lifecycle: Active
Owner: repository owner
Lead Orchestrator: assigned by Owner; governance context registered

## Authoritative artifacts
- reviews/QP-TR-002-closure.md: B02 Owner decision and closure; historical status-only debt subsequently resolved by QP-RV-VD-001
- assignments/QP-TR-003-C01-I01.md: completed B03 first-iteration assignment
- reviews/QP-RV-003-C01-I01-assignment.md: completed independent review assignment for B03
- reviews/QP-RV-003-C01-I01.md: PASS / ACCEPT recommendation at c70b8ac6c95ac69d1aabfb13f2afa7fd265addf9
- reviews/QP-TR-003-closure.md: B03 Owner acceptance and closure
- reviews/QP-RV-VD-001.md: independent PASS/CLOSE for B02/B03 administrative status-only verification @ f966fe7dfdb021de6ca0ec136168e29a5376c95f
- reviews/QP-RV-004-C01-I01-assignment.md: completed B04 first independent review assignment
- reviews/QP-RV-004-C01-I01.md: FAIL / REVISE at 8c961e7fd9d5c85b3bd1867319f8a0d0fa0cc1eb; QP-RV-004-F01 Medium
- assignments/QP-TR-004-C01-I02.md: B04 targeted correction completed at 1303c6289b11781de4022fae5c3d01bf585c2152, 2nd of 5 iterations
- reviews/QP-RV-004-C01-I02-assignment.md: active limited independent re-review of F01 and term index
- assignments/QP-TR-004-C01-I01.md: completed initial B04 assignment
- docs/browser-execution.md: selected browser-only operating approach; Owner-approved handoff protocol v1
- AGENTS.md: project rules
- prompts/translator.md: approved translator initialization prompt
- prompts/translation-assignment.md: reusable assignment template
- assignments/QP-TR-002-C01-I01.md: completed B02 first-iteration translation assignment
- reviews/QP-RV-002-C01-I01-assignment.md: completed independent B02 review assignment
- reviews/QP-RV-002-C01-I01.md: independent review FAIL / REVISE at 85a71013d7b56c919cb306c0744adce7bddab340
- assignments/QP-TR-002-C01-I02.md: completed B02 correction assignment
- reviews/QP-RV-002-C01-I02-assignment.md: completed limited independent review assignment
- reviews/QP-RV-002-C01-I02.md: independently verified PASS / ACCEPT recommendation at f3165e19964aee946054b6861dc7e8c04ee59aae
- prompts/reviewer.md: independent reviewer role
- reviews/QP-RV-001-assignment.md: pinned original B01 review contract
- reviews/QP-RV-001-R01-assignment.md: independent re-review of Owner corrections
- reviews/QP-RV-001-R02-assignment.md: limited independent traceability re-review; completed PASS / ACCEPT
- docs/execution-architecture.md: QP-AUTO-001 historical external execution design; deferred by Owner
- automation/contracts-draft.json: proposed machine-readable contract inventory
- docs/orchestrator-handoff.md: durable Lead Orchestrator recovery checkpoint
- docs/automated-block-translation.md: automation architecture description; Owner-confirmed five-iteration and acceptance policy; browser-only execution selected; external implementation deferred
- docs/terminology-traceability.md: Owner-approved normative index contract v1 (PD-01–PD-04)
- blocks/term-usage/: per-block professional terminology usage indexes
- dictionaries/terminology-issues.csv: deferred professional terminology issues (QP-TI-001)
- source/: designated English baseline: source/qupath-gui-strings.properties (QuPath v0.7.1)
- dictionaries/: UI and professional terminology imported byte-for-byte; Owner approved both files on 2026-12-10 at 817c4623f5e0bc02ea03752579785180a3547d63; professional CSV syntax corrected at daf998c68cf8b154fee08bdfef832849d037c49c
- blocks/en/ and blocks/ru/: source and translated blocks
- delta/: release change analysis
- dist/: complete localization deliverable

## Orchestration state
Owner approved lightweight structure, initial translation followed by incremental release maintenance, and separate ChatGPT sessions for blocks. Translator role and assignment template approved by Owner. QP-TR-001 originally published at 791aa829da3e81c28f2c90c4ef5cc0739cfa76a4 (53 keys; 25 index rows). QP-RV-001 was conducted externally; Owner provided RV-01–RV-08 dispositions. Owner-directed correction published with 27 term-usage rows; QP-RV-001-R01 returned PASS for technical, semantic, Owner compliance and scope checks; traceability FAIL. Owner approved PD-01–PD-04; index migrated to contract v1 with 27 occurrences and QP-TI-001 linkage. R01-01, R01-02 and R01-RISK-01 closed following R02 PASS. RV-01, RV-02, RV-03, RV-07 closed by Owner decision; RV-04 and RV-05 Owner compliance PASS in R01; traceability follow-up PASS; RV-06 registered as QP-TI-001 (non-blocking pending expert review); RV-08 verified already approved and without duplicate. Block inventory: blocks/README.md; 21 logical blocks, 24 work units, 894 unique keys. Exact source reconstruction verified before publication. Upstream baseline: QuPath v0.7.1, commit e0df3f61c833a728e72a79d388251fcbb2c9a0be, source blob 34cdde097af66e4f44b72d86c2442dde48e60708. No assembled release or upstream submission claimed.

B02 QP-TR-002 C01-I01 published candidate 20 keys, 9 professional occurrences and completion report at da21b7209d8446c10a157eaa314f08dabf5ff00c; Translator self-check PASS; subsequently independently reviewed. Review QP-RV-002 C01-I01 published at 85a71013d7b56c919cb306c0744adce7bddab340: technical PASS, nine professional occurrences structurally PASS, semantic FAIL / REVISE for QP-RV-002-F01 (General.remove must use approved Убрать, not Удалить). No other reviewer defects. At I01 review, nine professional usages were pending_review until Owner decision, including Detection → Обнаруженные объекты. C01-I02 correction published at c346c21db24891f5824acf9315cdf42f7141a266; scope verified, General.remove corrected, index unchanged. Review QP-RV-002 C01-I02 published at f3165e19964aee946054b6861dc7e8c04ee59aae; F01 RESOLVED, technical PASS, limited semantic PASS, index PASS, no new findings. Owner approved all nine contextual usages and directed B02 closure on 2026-12-11. See reviews/QP-TR-002-closure.md. Index status-only change verified by LO; separate independent verification was initially deferred; subsequently PASS under QP-RV-VD-001. B02 ACCEPTED; QP-TR-002/QP-RV-002 CLOSED. B03 QP-TR-003 C01-I01 translated 33/33 keys and 17 pending_review occurrences, with completion report, at f4794d41fbf5c39c38ba03d5742b600a2b31283d. Exact candidate publication comprised only three authorized files; LO verified scope. Source Toolbar.setDownsample contains 'factory', interpreted by Translator as 'factor', subsequently independently reviewed and accepted. QP-RV-003 C01-I01 independent review published at c70b8ac6c95ac69d1aabfb13f2afa7fd265addf9: 33/33 technical and semantic PASS, 17/17 professional occurrence coverage PASS, zero defects, one Low nonblocking upstream 'factory' typo. Owner approved all 17 contextual usages and B03 acceptance on 2026-12-11; index status-only update LO-verified, historical administrative verification debt recorded in reviews/QP-TR-003-closure.md and subsequently resolved by QP-RV-VD-001. B03 ACCEPTED; QP-TR-003/QP-RV-003 CLOSED.  QP-TI-001 awaits expert consultation and does not block publication. Both dictionaries are Owner-approved; Annotation entry status approved in QP-RV-001 and glossary amended. Other individually proposed entries remain subject to escalation. Known Annotation CSV defect corrected. Pilot and all review rounds completed. Owner accepted B01 on 2026-12-10 and authorized closure. QP-TR-001 and QP-RV-001 including R01/R02 CLOSED. See reviews/QP-TR-001-closure.md. Preferences → Предпочтения is already present in the UI glossary and approved by Owner. Build script follows source analysis. Upstream submission requires Owner approval.

## Automation design
Documented the target human-in-the-loop block translation approach in docs/automated-block-translation.md. Owner confirmed a maximum of five autonomous iterations per cycle, mandatory discussion on nonconvergence without acceptance, and explicit authorization for restart after clarification. Final acceptance remains with Owner. External infrastructure declined by Owner; browser-only workflow remains active.

## Execution architecture and continuity checkpoint
Owner selected browser ChatGPT plus GitHub, with human-mediated agent handoffs where automatic dispatch is unavailable. External n8n/PostgreSQL/Python service/OpenAI API deployment is deferred; AUTO-01–06 external implementation roadmap is inactive. See docs/browser-execution.md for the lightweight operating approach. Five-iteration limit and explicit Owner restart/acceptance remain binding. Next: dispatch independent limited B04 re-review QP-RV-004 C01-I02 for corrected F01 and merged Pixel/Pixel classification traceability. For replacement Lead Orchestrator follow docs/orchestrator-handoff.md after governance bootstrap and explicit Owner transfer. Update both documents after material changes.

## Browser protocol v1
B01–B03 accepted. B02 and B03 status-only index changes independently verified PASS by QP-RV-VD-001; corresponding administrative Verification Debt RESOLVED. B03 independent PASS c70b8ac6c95ac69d1aabfb13f2afa7fd265addf9 and explicit Owner acceptance. B04 QP-TR-004-C01-I01 candidate published at 72063cef947e363c77b92aabe1efffebebbf6957; three-file scope verified, report inspected; independent FAIL/REVISE, targeted C01-I02 correction published at 1303c6289b11781de4022fae5c3d01bf585c2152; limited independent re-review assigned. 3/24 blocks, 106/894 keys accepted; 21 blocks, 788 keys remain including B04. No external infrastructure.

## Administrative verification follow-up
QP-RV-VD-001 independently verified B02 (9/9) and B03 (17/17) status-only changes with zero findings, PASS/CLOSE at f966fe7dfdb021de6ca0ec136168e29a5376c95f. Evidence reconciled by LO against closure blob identities. This specific administrative Verification Debt is RESOLVED. No claim of new translation/runtime review.

## B04 review gate
QP-TR-004 C01-I01 candidate 72063cef947e363c77b92aabe1efffebebbf6957: 30/30 keys, 41 professional usage rows pending_review across 26 keys, self-validation PASS, authorized three-file scope verified. QP-RV-004 C01-I01 assigned at reviews/QP-RV-004-C01-I01-assignment.md; independent review FAIL/REVISE at 8c961e7fd9d5c85b3bd1867319f8a0d0fa0cc1eb; one Medium blocking QP-RV-004-F01 for misleading pixel overlay description. Correction C01-I02 published at 1303c6289b11781de4022fae5c3d01bf585c2152: one translated property and one translated_fragment field changed; all 41 usages remain pending_review. Limited QP-RV-004 C01-I02 independent re-review assigned, including many-to-one semantic traceability; no Owner contextual approval or block acceptance.

## Recovery checkpoint — 2026-12-11
Evidence baseline: 8c3f3e385dae38c77501b593b1b80657d5ea3707 (resolve current main on recovery).
- B01–B03 accepted, 3/24 units and 106/894 keys. B04 not accepted; 21 units and 788 keys remain including B04. B02/B03 administrative verification debt CLOSED by independent QP-RV-VD-001, 26/26 PASS; no runtime validation claimed.
- Active task QP-TR-004 / QP-RV-004, cycle 1 iteration 2 of 5. Initial candidate 72063cef947e363c77b92aabe1efffebebbf6957; first review FAIL 8c961e7fd9d5c85b3bd1867319f8a0d0fa0cc1eb, F01 Medium blocking. Correction assignment assignments/QP-TR-004-C01-I02.md @ 5399729a1d269d4738697a8be18d6f7836ecce2b.
- Owner reported previous Translator context exhausted and replacement session started. Replacement recovered pinned assignment and published corrected candidate and report at 1303c6289b11781de4022fae5c3d01bf585c2152; LO verified exact one-property and one-CSV-field delta, authorized three-file scope. This demonstrates successful task continuation without restarting cycle; no claim of automated dispatch.
- Corrected RU blob 0e066f275b9ef4d1ab03e45164dc1cb3fc018ad3; index blob 5dad4e6acc47c4a329db59133ddb277e4900c1ff; report reports/QP-TR-004-C01-I02.md blob 7bcd4318bc6e17c6eca7902c75c4c412acdcbb73. All 41 usage statuses pending_review.
- Active review assignment reviews/QP-RV-004-C01-I02-assignment.md @ 8c3f3e385dae38c77501b593b1b80657d5ea3707, blob 30a9b230212bea61552389b2d2c9e027bf3cedaf. Await Owner-mediated dispatch or published review report; execution not confirmed. F01 resolution and many-to-one Pixel/Pixel classification attribution require independent verdict; do not presume PASS.
- Next: inspect current main and reconcile any published review. On PASS obtain explicit Owner contextual approval and final acceptance; independently verify administrative index changes before closure, or explicitly record debt if deferred. On FAIL authorize scoped correction within five-iteration limit; after iteration 5 nonconvergence escalate to Owner, no automatic restart. B05 not assigned. QP-TI-001 open nonblocking.
- Governance: bootstrap from current pinned governance main, explicit Owner transfer to qupath-ru-localization, read registered software-localization profile and project rules. Browser-only ChatGPT/GitHub, separate Translator/Reviewer, Owner-mediated handoffs. No upstream submission without explicit Owner approval. No force updates; on concurrent changes reconcile and use expected-head CAS. Prior intermittent update_ref failures resolved; local non-force Git push was used once by Owner, no current publication blocker established.

## B04 C01-I02 independent result — Owner decision pending
Independent report reviews/QP-RV-004-C01-I02.md @ 41be46becc4d4b61b5757fbedae3f3ee32e2ef07 (blob e3c68dbcee7545e6bb35fa9adc21a75cb04d8389), FAIL/REVISE. Technical 30/30 PASS, F01 semantic correction independently RESOLVED, source occurrence coverage 41/41 PASS, target semantic traceability FAIL. New QP-RV-004-F02 Medium BLOCKING: Pixel and Pixel classification source occurrences in OverlayActions.showPixelOverlay.description both map to same Russian substring, violating auditable unique attribution under current traceability contract. All 41 usage_status pending_review. B04 not accepted.
LO recommendation for explicit Owner decision: prefer translation-only distinct-fragment correction over amending the normative contract. Proposed localized value: 'Показать или скрыть пиксельный слой с результатами классификации пикселей'. Proposed independent fragments: Pixel → 'пиксельный', Pixel classification → 'классификации пикселей'. This is a PROPOSAL, not yet authorized, not executed or reviewed. Owner may instead direct a contract change with a formal rationale. No C01-I03 launched; next gate is Owner decision. Existing QP-TI-001 unrelated and nonblocking.

## B04 C01-I03 — Owner decision and dispatch checkpoint
Owner explicitly approved the proposed F02 wording and distinct-fragment correction on 2026-12-11. Binding value: 'Показать или скрыть пиксельный слой с результатами классификации пикселей'. Pixel translated_fragment becomes 'пиксельный'; Pixel classification remains 'классификации пикселей'. Contextual 'слой' authorized only for this key; dictionaries and normative contract unchanged. All 41 usages remain pending_review. Active assignment assignments/QP-TR-004-C01-I03.md, iteration 3/5, READY_FOR_DISPATCH. Await corrected candidate, then limited independent review of F02 and F01 non-regression. No B04 acceptance or B05 dispatch. Prior review FAIL remains until independent verification.

## B04 C01-I03 — corrected candidate and independent review gate
Owner-approved correction published at e45843438eee4ba957a69ac1aca8be748a7295f2, parent bec649ae50a0f63ead68fff9af2b9b3a4b21c57b. LO verified exactly 3 authorized files: one B04 RU property changed; one CSV translated_fragment for Pixel changed to 'пиксельный'; Pixel classification remains 'классификации пикселей'. New RU blob 5ff49f846be8cc08049c7bdfa7d0a59ec4c33927, index blob ca2d48ace00db565e75d7d02ae4862d7cb7723b8, Translator report blob 67fe266bf275eb7519c77d1060d3f486448146bc. 30 keys and 41 source usage rows remain; all usages pending_review. Review assignment reviews/QP-RV-004-C01-I03-assignment.md published for limited independent verification of F02 resolution and F01 non-regression. B04 NOT ACCEPTED and no new iteration authorized. On independent PASS, seek explicit Owner contextual usage approvals and final block acceptance. No runtime QuPath checks claimed.
