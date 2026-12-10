# Professional terminology traceability — normative contract v1

Owner approved PD-01–PD-04 following QP-RV-001-R01. This document governs Translator and Reviewer. Historical indexes and assignments remain evidence of their original contracts.

## CSV schema

UTF-8, RFC 4180-compatible quoting, one file per block under blocks/term-usage/; header-only when empty.

```csv
block_id,property_key,term_en,term_ru,occurrence_index,source_fragment,translated_fragment,glossary_blob_sha,glossary_status,usage_status,issue_id
```

All fields required except issue_id, which is conditional. block_id and property_key identify the source value. term_en and term_ru are canonical professional glossary entries; for unregistered terms use the proposed canonical pair and not_registered. source_fragment and translated_fragment record actual corresponding text, including inflections and contextual equivalents. glossary_blob_sha is the exact Git blob SHA of the professional glossary used, including for unregistered terms assessed against it. Assignment and report revisions remain repository commit SHAs; verify the file at the pinned commit resolves to the recorded blob. Never use the enclosing commit SHA as glossary_blob_sha.

## Occurrences

Logical unique key: (block_id, property_key, term_en, occurrence_index). occurrence_index is a positive integer, starting at 1 independently for each canonical term in each source value, contiguous and ordered by English source occurrence. Record every independent occurrence, even when fragments are identical. Match actual corresponding translated occurrences, not necessarily target order. Index compounds as a unit; do not separately index nested components unless independently used. Do not infer usage from property keys or glossary example keys. Contextual mapping to a canonical term may differ from its dictionary equivalent; record the actual fragments and escalate unresolved mappings.

## Status and issues

glossary_status: approved, proposed, not_registered. Reflect actual dictionary entry status; do not independently approve entries.

usage_status: approved, pending_review, pending_expert_review. Approved requires evidence of contextual agreement under the applicable Owner decisions; otherwise use pending_review. This is not block acceptance. pending_expert_review requires issue_id referencing an existing record in dictionaries/terminology-issues.csv. Any nonempty issue_id must resolve to that register and the applicable usage. Escalate missing issue registration to the Lead Orchestrator; do not independently modify the register. Open issues explicitly deferred by Owner are non-blocking.

B01 precedent: Resolution / Разрешение remains approved in the glossary; multi-resolution / многоуровневое is pending_expert_review linked to QP-TI-001. Do not alter the translation or dictionary entry until Owner authorizes resolution.

## Validation

Independently scan source and target values; verify complete occurrence coverage, canonical mappings, actual fragments, unique logical keys, contiguous source-order numbering, CSV field count and quoting, blob identity, glossary and usage status evidence, issue referential integrity, and compound handling. Preserve index and translation consistency on revisions. Reviewer must independently reconstruct occurrences before comparing the submitted index. Report exceptions and do not claim acceptance.
