# Agent instructions



Use only the designated current English source, pinned to upstream release and commit when established. Do not reuse superseded source files. UI dictionary requires Owner validation; professional dictionary requires pathologist validation. Escalate unresolved terminology rather than silently changing approved terms.

Preserve keys, placeholders, escapes, control characters, and source structure. Check missing, extra and duplicate keys, syntax and terminology. Assemble deterministically in source order. Keep a small reproducible build script in the root once the source format is established.

For subsequent releases compare parsed keys and values against the previous approved baseline: translate additions, review changed values, remove deleted keys, preserve unchanged approved translations, review possible renames and reproduce new source structure. Record upstream version and revision, dictionary and translation revisions, and verification evidence. Tag completed full localization snapshots when authorized. Store delta analysis in delta/.


Translator and independent Reviewer work on explicitly assigned blocks. Maintainer approval is required for repository writes, terminology changes and release submissions. Record pinned inputs, findings and validation limitations in the contribution; no private governance access is required.
