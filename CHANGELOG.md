# Changelog

All notable changes to this project are documented here. Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versioning: [SemVer](https://semver.org/). Entries are timestamped in America/New_York.

## [Unreleased]

## [0.1.1] - 2026-12-22

_Logged 2026-12-22 14:45 -05:00 (EST) - Post-v0.1.0 cleanup and Power Platform provisioning_

_Logged 2026-12-22 15:07 -05:00 (EST) - First live coauthoring block (read/write verification) and version-tracking rule_

_Logged 2026-12-22 15:28 -05:00 (EST) - Canvas app source unpacked with pac CLI and tracked; local canvas-artifact cleanup; docs re-versioned_

### Added

- **Canvas app source (`src/powerApps/.unpacked/`, now tracked).** `v0.1.0_578EHRMReadinessTracker.msapp` was unpacked with Power Platform CLI 2.12.2. It is byte-identical (SHA-256) to the `document.msapp` inside the local export zip. Two layouts:
  - `layoutSourceCode/` (`pac canvas unpack --layout SourceCode`): `Src/App.pa.yaml`, `Src/Screen1.pa.yaml`, `Src/_EditorState.pa.yaml` and the `v0.1.0_578EHRMReadinessTracker.msapr` companion archive needed by `pac canvas pack`.
  - `layoutDefault/` (default "Experimental" layout, source format 0.30, deprecated by pac): `CanvasManifest.json`, `ControlTemplates.json`, `Src/App.fx.yaml`, `Src/Screen1.fx.yaml`, `Src/Themes.json`, `Src/EditorState/*.editorstate.json`, `Other/Src/*.pa.yaml`, `Connections/Connections.json` (empty), `Entropy/`, `pkgs/groupContainer_1.5.0.xml`.
  - Content is the blank app: `Theme: =PowerAppsTheme`, Screen1 with `ScreenContainer1` › `HeaderContainer1` / `MainContainer1` / `FooterContainer1`, no data sources. The live app is already ahead of this export (v0.1.1 coauthoring block above); the next export will capture it.
  - A privacy check found no author, connection, data-source, tenant ID, URL, name or email values.
- `src/powerApps/README.md`: folder layout (tracked vs local-only), what the export contains, the export → clean → unpack → review → hygiene refresh procedure, and the pack command.
- `docs/project/v0.1.1_DecisionLog.md`:
  - D-011: track the unpacked canvas source; raw exports stay local-only. This partly supersedes D-009.
  - D-012: the coauthoring version-tracking rule.
- `docs/project/v0.1.1_OpenQuestions.md`: Q11, the SharePoint `field_N` internal column names. Q9 (Training App template) marked resolved by D-011.
- The 10 SharePoint lists were imported from the v0.1.0 workbook. They are still in their raw imported state: the placeholder rows are present and the Choice columns have not been converted yet.
- A blank canvas app, "578 EHRM Readiness Tracker", was created with coauthoring enabled. Its first package export is stored locally only, under `src/powerApps/.zip/`, which stays git-ignored.
- **Canvas app, first coauthoring block (v0.1.1).** All 10 `Ehrm*` lists are connected to the app as data sources. This push verified live read and write access:
  - `App.OnStart`: `Set(varAppVersion, "0.1.1-p01")`. The `-p01` push suffix is dropped from the next block onward, which sets the bare version (`"0.1.2"`).
  - `Screen1` › `HeaderContainer1`: `lblHomeTitle` (ModernText "578 EHRM Readiness Tracker", Size 22, Semibold, FillPortions 1) and `lblHomeVersion` (ModernText `"v" & varAppVersion`, Width 160, right-aligned, accessible label "App version …").
  - `Screen1` › `MainContainer1`: `lblHomeDataCheck` (ModernText, Height 64, stretched). This is a temporary diagnostic label that shows the first `EhrmAppConfig` row's Title, proving SharePoint read access. It will be replaced when the Home screen is built.
- **Known data-model issue found during schema inspection:** the Excel import gave the SharePoint columns internal names `field_1`…`field_N`, and most columns came in typed as text (for example `EhrmAppConfig.IsActive_bool` is a Number). The display names are correct. The fix is pending a decision.

### Changed

- `.gitignore`: `src/powerApps/.unpacked/` is no longer ignored. `.msapp/`, `.zip/`, `.unzipped/`, `*.msapp` and `*.zip` stay ignored. The section comment no longer mentions the removed Training App template.
- `.vscode/settings.json` and `.vscode/578_EHRMReadinessTracker.code-workspace`: `src/powerApps/.unpacked/**` removed from `search.exclude`, so the tracked source shows up in search.
- `.vscode/tasks.json`:
  - The canvas unpack task now unpacks a chosen `.msapp` from `src/powerApps/.msapp/` into both `.unpacked/layoutSourceCode` (`--layout SourceCode`) and `.unpacked/layoutDefault`. It uses a new `msappFile` input; the default is the v0.1.0 file.
  - The pack task now builds from `layoutSourceCode`.
- Documentation updated for the tracked source:
  - `AGENTS.md` (layout line)
  - `src/README.md`
  - `.github/CONTRIBUTING.md` (local-only list, unpack step, what-not-to-commit)
  - `.github/instructions/repo-governance.instructions.md` (local-only paths)
  - `.github/instructions/power-fx.instructions.md` (the "Template" bullet replaced with "Exports and source")
  - `.github/agents/canvasCoauthoring.agent.md` (section 8: delete old layouts before unpacking)
  - `docs/project/v0.1.1_ProjectConventions.md` (folder map)
  - `README.md` (Components table links `src/powerApps/`, plus a new "Current state (v0.1.1)" summary)
- Re-versioned with `Rename-VersionedFile.ps1`. Old copies were archived and inbound links in `README.md`, `.github/CONTRIBUTING.md`, `.github/copilot-instructions.md` and `repo-governance.instructions.md` were updated:
  - `docs/project/v0.1.0_ProjectConventions.md` → `v0.1.1_ProjectConventions.md`
  - `v0.1.0_DecisionLog.md` → `v0.1.1_DecisionLog.md`
  - `v0.1.0_OpenQuestions.md` → `v0.1.1_OpenQuestions.md`
- Local-only cleanup, nothing committed:
  - The extracted export package moved from `src/powerApps/.zip/.unzipped/` to the documented `src/powerApps/.unzipped/v0.1.0_578EHRMReadinessTracker_20261222193240/`.
  - The empty `src/powerApps/local/` folder was removed.
- `src/scripts/pwsh/ProjectTools.psm1` (`Test-PrivatePath`): `src/powerApps/.unpacked/` is no longer a private prefix, and a `.msapr` file under it is allowed, so `Test-RepoHygiene.ps1` agrees with D-011. A `.msapr` anywhere else is still private.
- `.github/copilot-instructions.md`, `.github/instructions/power-fx.instructions.md` and `.github/agents/canvasCoauthoring.agent.md` now carry a permanent **canvas coauthoring version-tracking rule**. Each functional coauthoring change block is one patch version:
  - The agent runs `Update-ProjectVersion.ps1 -Part Patch` at the start of the block, which updates `VERSION` and `CHANGELOG.md`.
  - The agent logs every changed control and property in the CHANGELOG.
  - The agent sets `Set(varAppVersion, "X.Y.Z")` in `App.OnStart` in the same push.
  - The user updates the leading `vX.Y.Z` of `App.Description`, which is not exposed in YAML, before saving or publishing.
- `.github/copilot-instructions.md`, `.github/instructions/power-fx.instructions.md` and `.github/agents/canvasCoauthoring.agent.md` now carry a permanent **canvas coauthoring crash-safety rule**. Coauthoring pushes often crash Power Apps Studio and lose unsaved work. Work therefore goes one screen (or one small change) at a time, with a user Save before and after every push, and the next edit waits for the user's confirmation.
- `README.md`: status line updated to version `0.1.1`. The v0.1.0 release-notes link now points to the published release, because the archival script rotates release artifacts out of `docs/release-notes/`.
- `.gitignore`: removed the temporary v0.1.0 initial-publish exclusion block (`**/.gitkeep`, `dependabot.yml`, `canvasCoauthoring.agent.md`). The following are now tracked:
  - the `.gitkeep` folder placeholders: `.github/workflows/`, `assets/images/{icons,screenshots}/`, `docs/training/`, `docs/userGuides/`, `src/analytics/`, `src/scripts/pwsh/{devEnvironment,powerPlatform,sharePoint}/`, `tests/`;
  - `.github/dependabot.yml`;
  - the sanitized `.github/agents/canvasCoauthoring.agent.md`;
  - the facility branding images in `assets/images/logos/`: the Hines Analytics logo set (18 PNG + 18 SVG), the Hines DASH theme image, a VA banner and the mascot banner and icon set. These were approved by the owner for publication.
- `.gitignore`: a **temporary** rule (`src/sharePoint/*ServiceLineLeadership*.xlsx`) keeps the new service-line leadership roster workbook local-only until its content is reviewed for staff names and emails.

### Security

- `.github/agents/canvasCoauthoring.agent.md`: the tenant GUID, the other project's app GUID, and the internal UNC path were replaced with placeholders so the file is safe to publish.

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

[Unreleased]: https://va.ghe.com/software/578-EHRMReadinessTracker/compare/v0.1.1...HEAD
[0.1.1]: https://va.ghe.com/software/578-EHRMReadinessTracker/compare/v0.1.0...v0.1.1
[0.1.0]: https://va.ghe.com/software/578-EHRMReadinessTracker/releases/tag/v0.1.0
