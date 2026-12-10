# Agent instructions

Common governance: https://github.com/AleksandrUlianov/ai-development-governance (AGENTS.md and Constitution). Follow applicable common rules; escalate conflicts. Owner communication is Russian; administrative documentation is English.

Lead Orchestrator coordinates decomposition, dictionaries, review, assembly and release. Translator handles one assigned block; Reviewer independently checks it. Work in browser ChatGPT; use human-mediated chat handoffs when automatic dispatch is unavailable. Git mutations and upstream submissions require explicit Owner authorization.

Use only the designated current English source, pinned to upstream release and commit when established. Do not reuse superseded source files. UI dictionary requires Owner validation; professional dictionary requires pathologist validation. Escalate unresolved terminology rather than silently changing approved terms.

Preserve keys, placeholders, escapes, control characters, and source structure. Check missing, extra and duplicate keys, syntax and terminology. Assemble deterministically in source order. Keep a small reproducible build script in the root once the source format is established.

For subsequent releases compare parsed keys and values against the previous approved baseline: translate additions, review changed values, remove deleted keys, preserve unchanged approved translations, review possible renames and reproduce new source structure. Record upstream version and revision, dictionary and translation revisions, and verification evidence. Tag completed full localization snapshots when authorized. Store delta analysis in delta/. Update PROJECT_STATE.md after material changes with authorization.

Follow docs/browser-execution.md for Git-backed handoffs and bounded review cycles. Report publication is allowed only within explicit assignment scope; Reviewer remains independent and cannot edit candidate artifacts. LO maintains cycle state and recovery checkpoint.
