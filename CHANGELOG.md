# Changelog

All notable changes to this project are documented here. Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versioning: [SemVer](https://semver.org/). Entries are timestamped in America/New_York.

## [Unreleased]

## [0.1.0] - 2026-12-22

_Logged 2026-12-22 07:55 -05:00 (EST) - Initial scaffold and SharePoint data model_

_Logged 2026-12-22 14:35 -05:00 (EST) - Initial publish preparation: release drafts, privacy pass, temporary placeholder exclusions_

### Added

- Repository scaffold modelled on the EHRM Training App and Auto-Competencies repos: `.github/` (Copilot instructions, path-scoped instructions, prompts, issue templates, CODEOWNERS, SECURITY, CONTRIBUTING), `.vscode/` (workspace, settings, tasks, extensions), `docs/`, `src/`, `assets/`, `tests/`.
- Root governance files: `README.md`, `AGENTS.md`, `.gitignore`, `.gitattributes`, `.editorconfig`.
- Repository tooling in `src/scripts/pwsh/` (version bump, archive copy, re-versioning, hygiene check, release notes).
- SharePoint data model (10 lists, 164 columns) as the single Python source of truth `src/scripts/python/spModel.py`, with `buildSharePointWorkbook.py` generating:
  - `src/sharePoint/v0.1.0_EHRMReadinessTracker_SharePointImport.xlsx` (one table per list, Choices, ColumnDictionary, OpenQuestions sheets),
  - `src/sharePoint/v0.1.0_EHRMReadinessTracker_schema.json`,
  - `docs/data/v0.1.0_DataDictionary.md`.
- Seeded lists: 19 checklist items, 24 proposed 2027 reporting periods, application config.
- Project documentation: plan (milestones, testing, training), architecture, conventions, decision log, open questions.
- v0.1.0 release artifacts in `docs/release-notes/` (commit message, pull request body, release notes). They are used by the local-only release script, which commits, merges, tags and publishes the release on the enterprise repo and refreshes the public mirror `github.com/KCoderVA/578-EHRMReadinessTracker`.

### Changed

- Superseded the flat draft list `EHR_Readiness_SharePoint_List.xlsx` with normalized lists (see the workbook `ChangesFromDraft` sheet). Item 3.4 gate corrected to 2027-01-12.
- README: links to components that are not built yet (`powerApps`, `powerAutomate`, `analytics`) shown as planned; added a repositories-and-releases section.
- `CONTRIBUTING.md` and `SECURITY.md`: removed `config/` folder references inherited from the template repository.
- `.gitignore`: temporary, clearly marked block excluding empty `.gitkeep` placeholders, `dependabot.yml` and the template-copied `canvasCoauthoring.agent.md` from the initial publish; `docs/release-notes/releaseTemplates/` stays local-only.

### Security

- Staff names replaced with role titles in committed files (README, AGENTS.md, open questions, workbook `OpenQuestions` sheet), because the repository is mirrored publicly.

[Unreleased]: https://va.ghe.com/software/578-EHRMReadinessTracker/compare/v0.1.0...HEAD
[0.1.0]: https://va.ghe.com/software/578-EHRMReadinessTracker/releases/tag/v0.1.0
