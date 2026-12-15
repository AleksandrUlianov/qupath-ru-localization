# QuPath Russian Localization

An independent community project providing Russian localization for QuPath and a reproducible, human-governed multi-agent localization methodology.

## About the project

[QuPath](https://github.com/qupath/qupath) is an open-source platform for bioimage analysis, digital pathology and quantitative image analysis.

This project aims to:

- Make QuPath more accessible to Russian-speaking researchers and specialists.
- Establish consistent Russian terminology for digital pathology and bioimage analysis.
- Maintain localization across subsequent QuPath releases.
- Demonstrate a structured and reproducible approach to AI-assisted software localization.

The localization combines AI-assisted translation, independent review, professional terminology assessment, human acceptance and deterministic structural validation.

## Localization status

| Parameter | Value |
|---|---|
| Target QuPath version | v0.7.1 |
| Target language | Russian (ru) |
| Localization scope | Core GUI resource |
| Property keys | 894 |
| Translated keys | 894 |
| Translation coverage | 100% |
| Logical blocks | 21 |
| Translation work units | 24 |
| Accepted work units | 24 |
| Structural validation | PASS |
| GUI runtime validation | Pending |
| Initial localization completed | 2026-12-14 |

The initial Russian localization has been accepted within the project and contributed to the community-maintained [qupath-localization](https://github.com/zindy/qupath-localization) repository.

Community contribution: [Pull request #5](https://github.com/zindy/qupath-localization/pull/5).

This contribution is not part of the official QuPath distribution.

## Installation

1. Download the [Russian localization resource](dist/qupath-gui-strings_ru.properties).
2. Launch QuPath.
3. Drag and drop the downloaded properties file into the QuPath application window.
4. Open Preferences → Language & Regions → User-interface.
5. Select Russian, if available.
6. Restart QuPath if required.

Language availability depends on the QuPath version and its bundled Java runtime.

See the Known limitations section below if Russian does not appear in the language selection list.

## AI-assisted localization methodology

The project follows a **Human-governed multi-agent localization workflow**.

Rather than translating the entire resource file in a single large-language-model interaction, the process separates translation, independent review, terminology management, human acceptance and deterministic verification.

Its principal design characteristics are:

- **Context decomposition:** large resources are divided into logically related translation blocks.
- **Terminology-driven translation:** approved interface and professional glossaries guide translation decisions.
- **Separation of responsibilities:** Translator and Reviewer operate in independent AI sessions.
- **Iterative refinement:** review findings are addressed through controlled correction cycles.
- **Terminology traceability:** professional terminology usage is mapped to individual property keys and glossary revisions.
- **Human governance:** terminology decisions, acceptance and publication remain under human control.
- **Deterministic verification:** assembly and structural validation are performed using conventional Python scripts.

### Workflow overview

```mermaid
flowchart TD
    A[Pin upstream source] --> B[Decompose resource]
    B --> C[Prepare approved glossaries]
    C --> D[AI Translator]
    D --> E[Independent AI Reviewer]
    E --> F{Review passed?}
    F -->|No| G[Controlled correction]
    G --> D
    F -->|Yes| H[Human acceptance]
    H --> I[Deterministic assembly]
    I --> J[Structural validation]
    J --> K{Validation passed?}
    K -->|No| L[Investigate and correct]
    L --> I
    K -->|Yes| M[Localization artifact]
```

The initial localization was implemented using human-mediated coordination of AI agents. It did not rely on a fully automated multi-agent execution platform.

Detailed methodology: [Localization workflow](docs/localization-workflow.md).

Professional terminology contract: [Terminology traceability](docs/terminology-traceability.md).

Reusable agent instructions and assignment templates are available in the [prompts](prompts/) directory.

## Repository structure

```text
qupath-ru-localization/
├── source/                 Original English resource
├── blocks/
│   ├── en/                 English translation blocks
│   ├── ru/                 Accepted Russian blocks
│   ├── term-usage/         Professional terminology indexes
│   └── README.md           Block registry
├── dictionaries/           Terminology glossaries and issue register
├── delta/                  Incremental localization workspace
├── dist/                   Assembled Russian resource
├── docs/                   Methodology and technical documentation
├── prompts/                AI agent instructions and task templates
├── AGENTS.md               Repository-level agent instructions
├── build_localization.py   Deterministic assembly
├── validate_localization.py
├── LICENSE
└── NOTICE.md
```

## Building and validation

The build and validation scripts use the Python standard library. No external Python dependencies or AI services are required to reproduce the accepted localization artifact.

From the repository root, run:

```bash
python build_localization.py
python validate_localization.py
```

The build script assembles the Russian blocks in the order defined by the block registry, preserving their original bytes.

The resulting resource is written to:

```text
dist/qupath-gui-strings_ru.properties
```

The validation script checks:

- UTF-8 encoding.
- Expected key counts.
- Missing, unexpected and duplicate keys.
- Key order and spelling.
- Physical layout and multiline structure.
- Formatting placeholders and escape sequences.
- Unexpected empty values.
- Source and target artifact fingerprints.

A local validation report is generated under `reports/`.

The current scripts are pinned to the accepted QuPath v0.7.1 baseline. Their baseline parameters must be updated deliberately when preparing a subsequent localization revision.

### Accepted artifact fingerprints

| Parameter | Value |
|---|---|
| Physical lines | 1083 |
| File size | 132363 bytes |
| Git blob SHA | `3773ac0203b4f78493ac98dcfaf05c6fd4f13c8d` |

SHA-256:

```text
6d8350a72c89190bb6efa54d1bebf8d9cab8886929cd42d470f474b768c6610a
```

Structural validation does not replace semantic review or Java runtime testing.

## Maintenance for new QuPath releases

The project is designed for incremental localization rather than complete retranslation of every upstream release.

For each new release:

1. Pin the new upstream English resource.
2. Compare parsed keys and values against the previous accepted baseline.
3. Classify added, modified, removed and potentially renamed keys.
4. Preserve unchanged accepted translations.
5. Translate or review affected values.
6. Update terminology indexes and source structure.
7. Assemble and validate the new localization artifact.
8. Obtain maintainer acceptance before publication.

Delta analysis artifacts may be stored under `delta/`.

See [Agent instructions](AGENTS.md) and the [Localization workflow](docs/localization-workflow.md).

## Known limitations

### Language selection in QuPath v0.7.1

During testing of a Windows installation of QuPath v0.7.1, both Russian and German external resource bundles were detected, but neither language appeared in the user-interface language selection list.

The bundled Java runtime reported only five available locales. The `jdk.localedata` module was not present in the Java boot module layer.

This suggests a runtime localization limitation. Its exact cause and affected distributions require further investigation.

A similar symptom has been documented by the community for a macOS ARM64 distribution of QuPath v0.7.0.

### Validation scope

The initial localization has undergone AI-assisted semantic review, human terminology assessment and deterministic structural validation.

Java runtime parsing and complete visual verification of the localized graphical interface have not yet been completed.

The 100% translation coverage refers to the pinned core GUI resource, not every QuPath extension or user-interface component.

## Contributing

Contributions are welcome, particularly in the following areas:

- Russian interface terminology.
- Digital pathology and bioimage analysis terminology.
- Translation accuracy and linguistic consistency.
- GUI localization testing.
- Incremental localization of new QuPath releases.
- Improvements to the localization methodology and validation tools.

When reporting a translation issue, please include the QuPath version, affected property key where available, current translation, proposed correction and supporting context.

Professional terminology issues are tracked in [terminology-issues.csv](dictionaries/terminology-issues.csv).

Contributors should follow the approved glossaries, [agent instructions](AGENTS.md) and [terminology traceability contract](docs/terminology-traceability.md).

## Acknowledgements

This project builds upon the work of the QuPath authors, developers and contributors.

We also acknowledge the professional terminology expertise contributed by medical specialists and the support of the community-maintained localization project.

AI agents were used as translation and review instruments within a human-governed engineering process.

## License

The Russian localization and original supporting materials are distributed under the GNU General Public License, version 3 or, at your option, any later version (GPL-3.0-or-later), to the extent of the contributors' applicable rights.

Original QuPath material retains its upstream licensing terms.

See [LICENSE](LICENSE) for the full license text and [NOTICE.md](NOTICE.md) for provenance, attribution and modification notices.

This independent community project is provided without warranty.
