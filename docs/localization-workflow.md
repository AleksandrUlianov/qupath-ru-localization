# Human-governed multi-agent localization workflow

## 1. Purpose

This document describes the AI-assisted localization methodology developed and applied during the Russian localization of QuPath v0.7.1.

The methodology aims to produce technically valid, semantically accurate, terminologically consistent and maintainable software localization artifacts.

Its central principle is the separation of probabilistic AI-assisted activities from deterministic engineering verification and human decision-making.

The workflow can be adapted to other software localization projects with structured resource files.

## 2. Architectural principles

### 2.1. Authoritative inputs

Translation is performed against explicitly identified source resources, glossary revisions and technical contracts.

AI conversation history is not an authoritative source of project state.

Repository artifacts provide the persistent basis for translation, review and maintenance.

### 2.2. Context decomposition

Large localization resources are divided into logically related work units.

Decomposition reduces the amount of context required by individual AI agents and enables independent translation, review and correction.

Block boundaries must preserve the technical integrity of the original resource.

### 2.3. Separation of responsibilities

Translation and review are performed independently.

The Reviewer reconstructs verification from authoritative inputs rather than accepting the Translator's conclusions as evidence.

Human maintainers retain responsibility for acceptance and publication.

### 2.4. Explicit terminology management

Interface terminology and professional domain terminology are maintained separately.

Approved terminology is treated as a controlled project input rather than an informal translation preference.

Unresolved terminology is escalated for human assessment.

### 2.5. Deterministic verification

AI-assisted semantic assessment is complemented by reproducible programmatic checks.

Assembly and structural validation do not require an AI model.

## 3. Roles and responsibilities

| Role | Responsibility |
|---|---|
| Human Maintainer | Scope, decisions, acceptance and publication authorization |
| Domain Expert | Professional terminology assessment |
| Lead Orchestrator | Task coordination, context management and controlled correction cycles |
| AI Translator | Block translation, terminology indexing and self-validation |
| Independent AI Reviewer | Technical, semantic and terminology review |
| Build and Validation Tools | Deterministic assembly and structural verification |

The Lead Orchestrator coordinates the process but does not replace human acceptance authority.

In the initial implementation, the human maintainer mediated communication between AI sessions and authorized repository operations.

A dedicated orchestration platform is not required to apply this methodology.

## 4. Information model

The workflow operates on the following principal artifacts:

| Artifact | Purpose |
|---|---|
| Upstream resource | Authoritative source values and structure |
| Block registry | Work-unit boundaries and assembly order |
| English block | Immutable translation input |
| Russian block | Translation candidate or accepted translation |
| UI glossary | Controlled interface terminology |
| Professional glossary | Controlled domain terminology |
| Terminology usage index | Traceability between source, translation and glossary |
| Terminology issue register | Unresolved professional terminology |
| Translation assignment | Explicit translation scope and pinned inputs |
| Review assignment | Explicit review scope and candidate identity |
| Review findings | Evidence, defects and recommended corrections |
| Localization artifact | Deterministically assembled output |
| Validation report | Programmatic verification results |

Git commit and blob identifiers provide immutable references to relevant artifact revisions.

A commit identifies a repository revision. A blob identifies the exact content of an individual file.

These identifiers must not be used interchangeably.

## 5. End-to-end workflow

```mermaid
flowchart TD
    A[Upstream source acquisition] --> B[Baseline definition]
    B --> C[Logical decomposition]
    C --> D[Terminology preparation]
    D --> E[Translation assignment]
    E --> F[AI translation and self-validation]
    F --> G[Independent review]
    G --> H{Review result}
    H -->|FAIL| I[Correction assignment]
    I --> F
    H -->|BLOCKED| J[Resolve missing evidence or decision]
    J --> G
    H -->|PASS| K[Human acceptance]
    K --> L{All required blocks accepted?}
    L -->|No| E
    L -->|Yes| M[Deterministic assembly]
    M --> N[Structural validation]
    N --> O{Validation passed?}
    O -->|No| P[Investigate affected artifacts]
    P --> M
    O -->|Yes| Q[Publication readiness]
    Q --> R[Human publication decision]
```

The diagram describes the logical process. Transitions are controlled by assignments and human decisions rather than autonomous agent dispatch.

## 6. Phase 1 — Source acquisition and baseline definition

Obtain the original localization resource from an explicitly identified upstream release.

Record:

- Upstream repository.
- Release version.
- Commit SHA.
- Resource path.
- Resource blob SHA.
- Encoding.
- Property key count.
- Relevant structural characteristics.

Preserve the original resource without modification.

For the initial QuPath localization, the baseline is QuPath v0.7.1.

## 7. Phase 2 — Logical decomposition

Divide the source resource into logically coherent translation blocks.

A block may correspond to a menu, dialog, preference group, functional subsystem or another meaningful interface context.

Decomposition must satisfy the following conditions:

- Every source property belongs to exactly one block.
- No multiline property is split between blocks.
- Source ordering is preserved.
- Comments and structural boundaries are retained.
- Concatenation of English blocks reproduces the original source bytes.

Maintain a block registry defining boundaries, order, key counts and acceptance status.

The initial QuPath resource was divided into 21 logical blocks and 24 translation work units.

See the [block registry](../blocks/README.md).

## 8. Phase 3 — Terminology preparation

### 8.1. Interface glossary

Maintain consistent translations for general user-interface terminology.

Examples include menu actions, preferences, navigation elements and common interaction concepts.

The interface glossary requires maintainer approval.

### 8.2. Professional glossary

Maintain terminology specific to the application domain.

For QuPath, relevant domains include:

- Histology and pathology.
- Microscopy.
- Bioimage analysis.
- Image processing.
- Object classification.
- Spatial analysis.
- Quantitative measurements.

Professional terminology requires appropriate domain expertise.

### 8.3. Terminology issues

If an approved translation is unavailable, ambiguous or unsuitable in context, record the issue and escalate it.

Do not silently redefine approved terminology.

An explicitly deferred issue may be treated as non-blocking when authorized by the maintainer.

See [Glossaries](../dictionaries/README.md).

## 9. Phase 4 — Translation assignment

Create an explicit assignment for one translation work unit.

The assignment identifies:

- Task and block identifiers.
- Source path and revision.
- Applicable glossary revisions.
- Professional glossary blob identity.
- Terminology traceability contract.
- Expected output paths.
- Applicable terminology decisions.
- Authorized repository operations.

For correction tasks, identify the previous candidate and relevant review findings.

An agent must not begin work when required inputs are missing.

See the [translation assignment template](../prompts/translation-assignment.md).

## 10. Phase 5 — AI-assisted translation

The Translator loads the assigned English block, approved glossaries and applicable technical instructions.

The Translator produces:

1. A Russian properties block.
2. A professional terminology usage index.
3. Self-validation results.
4. Unresolved terminology questions, where applicable.

Translation must preserve property keys, order, comments, placeholders, escape sequences, multiline syntax and other protected technical elements.

Only human-readable localization values are translated.

The Translator must not independently modify approved glossaries, accept its own translation or publish unrelated artifacts.

See the [Translator instructions](../prompts/translator.md).

## 11. Phase 6 — Professional terminology traceability

For each applicable professional term occurrence, record the relationship between:

- Source block.
- Property key.
- Canonical English term.
- Canonical Russian term.
- Actual source fragment.
- Actual translated fragment.
- Occurrence index.
- Professional glossary blob.
- Glossary and usage statuses.
- Related terminology issue, if applicable.

The terminology usage index distinguishes canonical glossary entries from their actual contextual realization.

This enables impact analysis when professional terminology is revised.

The complete normative schema and validation requirements are defined in the [terminology traceability contract](terminology-traceability.md).

## 12. Phase 7 — Independent review

The Reviewer operates independently from the Translator and evaluates an explicitly identified candidate.

Review covers three principal dimensions.

### Technical integrity

Verify property keys, structure, placeholders, escapes, formatting, multiline syntax and protected elements.

### Semantic and linguistic integrity

Verify meaning, natural target-language usage, interface suitability and terminology consistency.

### Terminology traceability

Independently reconstruct professional term occurrences before comparing them with the submitted terminology usage index.

Verify occurrence coverage, contextual mappings, glossary identity and issue references.

Review findings should identify affected property keys, severity, defects and proposed corrections.

The overall review result is one of:

- `PASS`
- `FAIL`
- `BLOCKED`

A review result is not equivalent to human acceptance.

See the [Reviewer instructions](../prompts/reviewer.md) and [review assignment template](../prompts/review-assignment.md).

## 13. Phase 8 — Controlled correction cycles

When review identifies defects, the coordinating role prepares a correction assignment.

The correction assignment references the previous candidate and the findings to be addressed.

The Translator produces a revised candidate.

The Reviewer verifies the correction within the assigned scope, preserving previous valid conclusions where applicable.

The cycle continues until the candidate passes review or an unresolved blocker requires human intervention.

Agents must not automatically dispatch subsequent iterations or independently change the acceptance criteria.

## 14. Phase 9 — Human acceptance

The human maintainer evaluates the reviewed candidate, unresolved terminology and known limitations.

A block is accepted only after an explicit acceptance decision.

Professional terminology questions may require domain expert assessment before acceptance.

Human acceptance establishes the approved translation baseline for subsequent assembly and maintenance.

## 15. Phase 10 — Deterministic assembly

After all required blocks are accepted, assemble them in the exact order defined by the block registry.

The assembly process must not introduce additional separators or modify accepted block bytes.

For QuPath, assembly is implemented by `build_localization.py`.

The resulting artifact is stored in `dist/`.

Record artifact fingerprints to enable reproducibility checks.

## 16. Phase 11 — Structural validation

Run the deterministic validation tool against the pinned English source and assembled target resource.

For the current QuPath baseline, `validate_localization.py` checks encoding, key counts, key sets, ordering, physical layout, multiline structure, placeholders, escapes, unexpected empty values and artifact fingerprints.

Validation results distinguish:

- `PASS`: implemented checks completed without findings.
- `FAIL`: one or more implemented checks failed.
- `BLOCKED`: required inputs could not be processed.

Structural validation does not establish semantic correctness or runtime compatibility.

Java runtime parsing and visual interface testing are separate verification activities.

## 17. Phase 12 — Publication

Publication requires a human decision based on:

- Accepted translation scope.
- Review results.
- Structural validation results.
- Runtime verification status.
- Known limitations.
- Licensing and attribution requirements.

Do not represent an untested localization as fully runtime-verified.

Community contributions and official upstream submissions are separate publication activities.

## 18. Incremental localization

For subsequent upstream releases, compare parsed source keys and values against the previous accepted baseline.

Classify changes as:

| Change | Required action |
|---|---|
| Added key | Translate and review |
| Modified value | Review and update translation |
| Removed key | Remove corresponding translation |
| Unchanged key and value | Preserve accepted translation |
| Potential rename | Assess semantic equivalence |
| Structural change | Reproduce the new source structure |

Update affected terminology usage indexes and block boundaries.

Reassemble and validate the complete resource against the new baseline.

Baseline-specific validation parameters must be updated explicitly.

## 19. Implementation and automation boundaries

The methodology is independent of a specific AI model or orchestration platform.

The initial QuPath localization used separate AI sessions for translation and review, human-mediated coordination, Git-based artifact management and Python-based deterministic verification.

Potential future automation includes:

- Assignment generation.
- Agent dispatch.
- Candidate artifact collection.
- Review routing.
- Correction-cycle management.
- Terminology impact analysis.
- Upstream change detection.

These are extension opportunities, not claims about the initial implementation.

Any automated implementation should preserve independent review, explicit artifact identities, controlled repository permissions and human acceptance gates.

## 20. Initial implementation results

The initial Russian localization of QuPath v0.7.1 produced:

- 894 translated property keys.
- 21 logical blocks.
- 24 accepted translation work units.
- Separate UI and professional glossaries.
- Per-block professional terminology usage indexes.
- Deterministic assembly and structural validation tools.
- A complete Russian core GUI resource.

Structural validation passed.

Complete Java runtime and graphical interface verification remain pending.

These results demonstrate the practical application of the methodology to the specified localization scope. They do not constitute a comparative evaluation of AI-assisted and conventional translation approaches.
