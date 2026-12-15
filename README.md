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
| GUI runtime validation | Russian menus verified on Windows with the startup script. Full review pending. |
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

If the list shows only English, try the [startup script](#language-selection-workaround).

<a name="russian-startup-script"></a>

### Language selection workaround

Use this script if your installed translation is missing from the language list. The example uses Russian (`ru`). For another language, change only the value of `languageTag` to match your installed resource. For example, use `de` for `qupath-gui-strings_de.properties`. Use a hyphen in the tag where the filename separates language and region with an underscore.

| Language | Language tag | Resource file suffix |
|---|---|---|
| Russian | `ru` | `_ru.properties` |
| German | `de` | `_de.properties` |
| French | `fr` | `_fr.properties` |
| Spanish | `es` | `_es.properties` |
| Italian | `it` | `_it.properties` |
| Chinese | `zh` | `_zh.properties` |
| Chinese (China) | `zh-CN` | `_zh_CN.properties` |
| Japanese | `ja` | `_ja.properties` |
| Portuguese (Brazil) | `pt-BR` | `_pt_BR.properties` |

These examples illustrate naming conventions. The workaround was verified only with Russian on Windows using QuPath v0.7.1 and its bundled Java 25.0.2.

1. Install the translation by dragging its `.properties` file into QuPath.
2. Create a Groovy script in the QuPath script editor, paste the code below and set `languageTag`.
3. Run it once and check the menus. For Russian, File, Edit and View should appear as **Файл**, **Правка** and **Вид**.
4. Save the script as `qupath_language_startup.groovy` in a permanent folder you control.
5. In **Preferences → General → Startup script**, select the saved file. If you already use a startup script, integrate the code into it instead of replacing it.
6. Restart QuPath and check that the selected translation loads automatically.

```groovy
import qupath.lib.gui.localization.QuPathResources
import javafx.application.Platform

// Change this value to match your installed translation.
def languageTag = "ru"

Platform.runLater {
    Locale.setDefault(Locale.Category.DISPLAY, Locale.forLanguageTag(languageTag))
    QuPathResources.getLocalizedResourceManager().refresh()
    println "Requested interface language: " + languageTag
}
```

The script runs after the interface opens, so English may appear briefly. It changes the display language for the current session and leaves number formatting alone. The language list itself stays unchanged.

To undo the workaround, clear the startup script setting or remove the added code from your existing script, then restart QuPath.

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

On this installation, the bundled runtime lacked `jdk.localedata` and exposed only five locales. QuPath builds its list of candidate languages from those locales, so Russian and German never reached the resource check. See [QuPath issue #2265](https://github.com/qupath/qupath/issues/2265) for diagnostics and a proposed packaging change. We have not tested a rebuilt distribution.

A similar symptom has been documented by the community for a macOS ARM64 distribution of QuPath v0.7.0.

### Validation scope

The initial localization has undergone AI-assisted semantic review, human terminology assessment and deterministic structural validation.

QuPath loaded the Russian resource and displayed Russian menus after a restart with the startup script. Some labels remained in English. Their source has not been investigated. A separate Java parsing test and a full visual review are still pending.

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
