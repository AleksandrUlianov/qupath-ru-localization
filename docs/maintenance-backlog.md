# Maintenance and upstream contribution backlog

Registered 2026-12-15 by Owner direction. All tasks PLANNED; no dispatch or execution implied. The accepted translation remains immutable unless separately authorized.

## QP-PUB-001 — Public repository readiness

Goal: make the canonical localization project accessible from accepted community PR #5 without exposing confidential information.

Scope: audit current tree and reachable Git history/refs for secrets, personal data, local paths, private corporate material, prompts, reports and private governance dependencies; check licensing and attribution (including GPL version applicability, per-file notices and full license text); prepare English public README and reproducibility instructions; identify remediation and any history-cleanup requirements. Review visibility implications including GitHub metadata. Do not expose private governance repository. Do not rewrite history or change visibility without separate explicit Owner authorization.

Acceptance: audit report with evidence, limitations and findings; approved remediation complete; license and README reviewed; Owner explicitly authorizes visibility change; verify anonymous access to project and link from community PR. If safe publication of existing history is infeasible, escalate alternative sanitized public repository. No automatic publication.

## QP-UPSTREAM-001 — Localization regression investigation and bug report

Goal: reproducible evidence and actionable report to official https://github.com/qupath/qupath.

Evidence: Windows 0.7.1, bundled Java 25.0.2, boot-layer jdk.localedata absent, five locales, ru/de unavailable, both external bundles detected, only English selectable. Community README reports macOS arm64 0.7.0 analogous symptom. Preliminary issue search for jdk.localedata returned zero; localization language runtime returned #2190 (extension-aware API proposal; title only assessed). Duplicate search incomplete.

Scope: inspect exact tagged source and build configuration for 0.6.0, 0.7.0 and 0.7.1; trace QuPathResources and Preferences language enumeration, Gradle/jlink/jpackage module selection; distinguish boot-layer absence from system module absence using ModuleFinder.ofSystem or java --list-modules; reproduce and document environment, steps, expected/actual results, logs and regression bounds. Check existing issues/PRs and contribution templates. Identify root cause or explicitly record remaining uncertainty; prepare English report and suggested fix. Owner approval before submitting official Issue.

Acceptance: evidence-backed report, reproducible steps, bounded claims, duplicate check, Owner-approved submission and recorded official Issue URL. No claim that every 0.7.x package is affected.

## QP-UPSTREAM-002 — Upstream corrective contribution

Conditional on QP-UPSTREAM-001 findings and Owner authorization. Goal: minimal maintainable fix, ideally an accepted upstream PR. Evaluate packaging module inclusion and any necessary language enumeration correction; agree scope with maintainers where practical; prepare separate fork/branch, targeted tests and packaged-runtime verification, regression checks and independent review. Verify external Russian and German bundles selectable and preference persists after restart; distinguish tested platforms from untested. Obtain Owner approval before publishing changes or opening PR. Track maintainer disposition; merge is external decision, not guaranteed. If fix is infeasible, record blocker and retain actionable bug report.

## Governance

English authoritative records, Russian Owner discussion. Separate authorization for remediation writes, visibility change, upstream Issue, fork/code changes and PR. No automatic dispatch. Existing translation acceptance and administrative closure are not reopened by these tasks.
