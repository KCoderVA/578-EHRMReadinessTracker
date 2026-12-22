# Changelog

All notable changes to this project are documented here. Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versioning: [SemVer](https://semver.org/). Entries are timestamped in America/New_York.

## [Unreleased]

## [0.1.7] - 2026-12-22

_Logged 2026-12-22 18:33 -05:00 (America/New_York) - Release v0.1.7 preparation (documentation and release artifacts only; no app change, no version bump)_

This is the first published release since v0.1.0. v0.1.1 was committed and pushed to its branch (`pr/release-v0.1.1`) but never merged, tagged or released, so the v0.1.7 PR, tag and GitHub release carry **all changes from v0.1.1 through v0.1.7**.

### Added

- `docs/release-notes/v0.1.7_commitMessage.md`, `v0.1.7_pullRequest.md` and `v0.1.7_releaseNotes.md`: the verbose release artifacts covering v0.1.1–v0.1.7 and the canvas app build plan.

### Changed

- `README.md`: the "Current state" section now describes v0.1.7: the live app (`scrHome`, `scrHelp`), the planned SharePoint list rebuild from the per-list templates, the build plan, and what doesn't exist yet. Quick start adds the per-list template generator.
- `src/powerApps/README.md`: notes that the tracked unpacked source is still the blank v0.1.0 export and the live app is at v0.1.7. A fresh export and unpack is pending.

### Removed

- `docs/release-notes/v0.1.1_commitMessage.md`, `v0.1.1_pullRequest.md` and `v0.1.1_releaseNotes.md`: never published. Their content is folded into the v0.1.7 artifacts, and they were archived locally before removal.

_Logged 2026-12-22 18:20 -05:00 (America/New_York) - Canvas app design and build plan (documentation only; no app change, no version bump)_

### Added

- `docs/architecture/v0.1.7_CanvasAppBuildPlan.md`: the complete design for the finished canvas app and the order to build it in. It assumes the owner has rebuilt the SharePoint lists. Contents:
  - **Current state** of the live app (v0.1.7: `scrHome` and `scrHelp`, both static).
  - **Roles:** 6 roles plus a "no role" state, and how the app resolves them from `EhrmUserRoles`, with the `EhrmServices` chief and assistant emails as a fallback. Role variables (`varIsOwner`, `varIsSuper`, `varIsExec`, `varIsExecLead`, `varIsReporter`, `varIsRegistered`), a note that SharePoint permissions are the real security boundary, and a capability-by-role permission matrix.
  - **Navigation:** a Mermaid screen map of 11 screens and the shared role-aware nav bar.
  - **`App.OnStart`:** the start-up data loads (`Concurrent` into `colConfig`, `colCatalog`, `colPeriods`, `colServices`, `colMyRoleRows`) and the config-driven variables.
  - **Check-in lifecycle:** a submission status state diagram (Not Started, Draft, Late, Submitted, Returned, Missed) and review status, response key and batch-save pattern, trend rules, the roll-up columns and the RAG formula, and the SBAR trigger rules.
  - **Per-screen specification:** `scrHome`, `scrCheckIn`, `scrWorkflowPlan`, `scrSbar`, `scrAttest`, `scrHistory`, `scrOversight`, `scrSubmissionView`, `scrSbarQueue`, `scrAdmin` and `scrHelp`.
  - **Writes and audit:** the write and audit-log table for every user action, and the Person-column claims pattern.
  - **Flows:** what the app expects from each Power Automate flow.
  - **Roadmap:** blocks in five phases (A shell/theme, B data foundation, C check-in, D oversight, E admin/polish) mapped to milestones M1–M6, plus per-block testing and the assumptions still to confirm.

### Changed

- `docs/project/v0.1.1_OpenQuestions.md`: added OQ 12 (may assistant managers attest on the chief's behalf?) and OQ 13 (who may return a submitted check-in to draft?).
- `docs/README.md`, `README.md`: link the new build plan.

_Logged 2026-12-22 17:49 -05:00 (America/New_York) - Canvas block: rename Screen1 to scrHome (accessibility)_

### Changed

- **Canvas app, live coauthoring pushes `p09` and `p10`** (completed and saved by the user 2026-12-22 18:06 -05:00):
  - `p09`: screen `Screen1` renamed to **`scrHome`**. This fixes the accessibility checker suggestion `ReadableScreenNameNeeded`, and `get_accessibility_errors` now reports zero issues. Related changes:
    - `scrHelp` > `btnHelpBack.OnSelect` now uses `Navigate(scrHome, ScreenTransition.None)`;
    - `_EditorState.ScreensOrder` lists `scrHome, scrHelp`;
    - `App.StartScreen: =scrHome` is newly set;
    - `App.OnStart` sets `varAppVersion` to `"0.1.7"`.
  - The re-sync after `p09` matched exactly, with no duplicate `Screen1`. App Checker found no issues.
- `README.md` status line set to `0.1.7`. `src/powerApps/README.md` now says the live app (home shell, `scrHelp`, `scrHome` rename) is ahead of the v0.1.0 unpacked export.

### Fixed

- `p10`: after `p09`, Studio crashed and then showed `scrHome` as a 500 x 200 black box in the editor and in Preview. The rename had lost the screen's implicit size defaults, so `ScreenContainer1` (`Width/Height = Parent`) shrank to 500 x 200. The fix sets `scrHome.Width: =Max(App.Width, App.MinScreenWidth)` and `scrHome.Height: =Max(App.Height, App.MinScreenHeight)` explicitly. The user confirmed the screen renders normally. This completes the same block, so the version was not bumped again.
- `.github/agents/canvasCoauthoring.agent.md` §6 has a new gotcha: renaming a screen loses its default size, so always set `Width`/`Height` explicitly in the same push.

## [0.1.6] - 2026-12-22

_Logged 2026-12-22 17:42 -05:00 (America/New_York) - Canvas block: Help button in home navigation_

### Added

- **Canvas app, live coauthoring push `p08`** (pushed and saved by the user 2026-12-22 17:47 -05:00. Navigation tested in Preview by the user):
  - `Screen1` > `conHomeNav`: new `btnHomeNavHelp` (ModernButton, `ButtonAppearance.Secondary`, `ButtonLayout.TextOnly`, `Width` 110, `Height` 36), the last item in the nav bar. Its `OnSelect` is `Navigate(scrHelp, ScreenTransition.None)` and its `Text`, `Tooltip` and `AccessibleLabel` are set. `scrHelp` > `btnHelpBack` returns to `Screen1`.
  - `App.OnStart`: `Set(varAppVersion, "0.1.6")`.
- No SharePoint data source is referenced.

## [0.1.5] - 2026-12-22

_Logged 2026-12-22 17:35 -05:00 (America/New_York) - Canvas block: Help and about screen (scrHelp)_

### Added

- **Canvas app, live coauthoring push `p07`** (pushed 2026-12-22 17:40 -05:00 and saved by the user. Studio briefly crashed afterwards; re-sync `s11` confirmed the full push survived):
  - New screen `scrHelp` ("Help and about"), added to `_EditorState.ScreensOrder` after `Screen1`.
  - `conHelpRoot` (vertical AutoLayout, `Width/Height = Parent`) holds:
    - `conHelpHeader`, a navy header containing:
      - `btnHelpBack` (ModernButton, Secondary; `OnSelect` = `Set(varNavSection, "home"); Navigate(Screen1, ScreenTransition.None)`);
      - `lblHelpTitle`;
      - `lblHelpVersion` (`"v" & varAppVersion`).
    - `conHelpBody`, a white panel with `LayoutOverflowY: LayoutOverflow.Scroll` and five heading/body label pairs:
      - `lblHelpPurposeHead` / `lblHelpPurpose`;
      - `lblHelpChecklistHead` / `lblHelpChecklist`: the three section names come from the ChecklistCatalog. The text gives no item count, because item 2.2 is an open question;
      - `lblHelpWorkflowHead` / `lblHelpWorkflow`;
      - `lblHelpSbarHead` / `lblHelpSbar`: says the SBAR trigger rules are still being confirmed;
      - `lblHelpContactHead` / `lblHelpContact`: names the team only, with no staff names.
  - `App.OnStart`: `Set(varAppVersion, "0.1.5")`.
- The screen is static and uses no data source. It isn't linked from the home screen until 0.1.6.

### Notes

- The server leaves out `ModernText.Height` when it equals the default (32) and keeps everything else as authored.

## [0.1.4] - 2026-12-22

_Logged 2026-12-22 17:28 -05:00 (America/New_York) - Canvas block: go-live countdown banner_

### Changed

- **Canvas app, live coauthoring push `p06`** (pushed and user-saved 2026-12-22 17:32 -05:00):
  - `App.OnStart`: `Set(varAppVersion, "0.1.4")`; added `Set(varGoLiveDate, Date(2027, 1, 4))`, the single go-live date constant for future screens.
  - `Screen1` > `conHomeBanner` > `lblHomeBanner.Text`: the static go-live sentence is replaced by a live countdown that uses `DateDiff(Today(), Coalesce(varGoLiveDate, Date(2027, 1, 4)), TimeUnit.Days)` inside `With({daysLeft: ...})`. It shows "N days until…", "Tomorrow is…", "Today is…" or "…went live (N days ago)", then the existing "Reporting-period dates are not configured yet." The `Coalesce` keeps the label correct in Studio before OnStart has run.
- No SharePoint data source is referenced.

## [0.1.3] - 2026-12-22

_Logged 2026-12-22 17:02 -05:00 (America/New_York) - Per-list SharePoint import templates (Person columns omitted)_

### Added

- `src/scripts/python/buildListImportTemplates.py`: self-contained generator that builds **one import-ready Excel file per SharePoint list** (`src/sharePoint/listImports/v0.1.3_<ListName>.xlsx`, 10 files) from the combined workbook `v0.1.1_EHRMReadinessTracker_SharePointImport.xlsx`. The populated `EhrmServices` roster (141 units) and the seeded lists (ReportingPeriods 24, ChecklistCatalog 19, AppConfig 13) carry over. Run: `py -3.14 src\scripts\python\buildListImportTemplates.py` (optional `--source`, `--version`, `--out`).
  - Leaves out all 8 `*_person` columns, because the SharePoint *From Excel* import cannot create Person or Group columns. The email text columns (`ServiceChiefEmail_text`, `AssistantManagerEmails_text`, `ReportsToEmail_text`, `ActorEmail_text`) stay single-line text.
  - Converts every cell to a real Excel type based on the column suffix: `_bool` becomes Yes/No, `_date` a date, `_dt` a date-time, and `_num` a number. This fixes the first import, where blank sample cells made SharePoint create bool, date and person columns as Number. If a list's first real row has blank cells, the script adds a fully populated `SAMPLE-DELETE-AFTER-IMPORT` row at the top (this applies to EhrmServices and EhrmChecklistCatalog); the existing sample rows are filled in.
  - Each file holds one table (`tblXxx`) and an `ImportGuide` sheet showing the import-wizard type, required flag, choices and description for each column.
- `src/sharePoint/listImports/README.md` (generated by the script) contains:
  - the files table and the import steps;
  - a **Person columns to add manually** table covering list, exact column name, single or multiple selection, required flag, and which column to fill it from;
  - the Choice values for each column, and the column types for each list;
  - a note that lists created *From Excel* get internal names `field_N`.

### Changed

- `src/sharePoint/README.md`: points to the per-list templates and the manual Person-column steps.

### Notes

- The generated `listImports/*.xlsx` files are local-only: the existing `*.xlsx` ignore rule covers them, and the only exception is `src/sharePoint/v*_*.xlsx`. Rebuild them with the script.
- Plan: the owner deletes the 10 imported lists and the 10 canvas data sources, re-imports the lists from these files, adds the Person columns by hand, and re-adds the data sources. The canvas app is unchanged in this change set (`varAppVersion` stays `0.1.2` until the next coauthoring block).

## [0.1.2] - 2026-12-22

_Logged 2026-12-22 16:41 -05:00 (America/New_York) - Canvas home screen shell (header, navigation bar, period banner placeholder)_

_Logged 2026-12-22 16:58 -05:00 (America/New_York) - Block pushed, reordered in two single-container pushes after a Studio crash, verified by re-sync_

Canvas coauthoring block v0.1.2: the first real screen layout. It is data-independent and reads no SharePoint list, because most list columns still have the types the Excel import gave them (see Q11 in the open questions).

### Added

- **`App.OnStart`**: `Set(varNavSection, "home")`. This is the active navigation section; it drives the highlighted nav button.
- **`Screen1` → `lblHomeUser`** (ModernText, in `HeaderContainer1`): `Text` `="Signed in as " & User().FullName`, white, right-aligned, `Width` 300.
- **`Screen1` → `conHomeNav`** (GroupContainer AutoLayout, horizontal, `Height` 52, `LayoutGap` 8, `LayoutOverflowX` `LayoutOverflow.Scroll`). It sits directly under the header and holds five ModernButtons (`Width` 170, `Height` 36, `Layout` `ButtonLayout.TextOnly`). Each button's `Appearance` is `ButtonAppearance.Primary` when `varNavSection` matches its section and `ButtonAppearance.Secondary` otherwise.
  - `btnHomeNavHome` "Home": `OnSelect` `Set(varNavSection, "home")`.
  - `btnHomeNavCheckIn` "My check-in", `btnHomeNavSbar` "SBAR escalations", `btnHomeNavOversight` "Executive oversight" and `btnHomeNavAdmin` "Admin": `OnSelect` shows an information `Notify` saying the feature is coming in a later version. The screens don't exist yet.
- **`Screen1` → `conHomeBanner`** (GroupContainer AutoLayout, `Height` 56, light amber `RGBA(255, 244, 206, 1)`) with `lblHomeBanner`. The static text gives the first check-in and go-live date (Monday, January 4, 2027) and says the reporting-period dates aren't configured yet. It will bind to `EhrmReportingPeriods` once those columns are typed.
- **`Screen1` → `lblHomeWelcome`** (`="Welcome, " & User().FullName`, 18 pt semibold) and **`lblHomeIntro`** (purpose of the app and what each nav section will do), in `MainContainer1`.
- **`Screen1` → `lblHomeFooter`** in `FooterContainer1`: "Edward Hines Jr. VA Hospital - Federal EHR go-live readiness tracker", 11 pt grey.

### Changed

- **`App.OnStart`**: `varAppVersion` changed from `"0.1.1-p01"` to `"0.1.2"`.
- **`HeaderContainer1`**: `Fill` is navy `RGBA(0, 48, 135, 1)`, `Height` 75 → 64, `LayoutGap` 8. `lblHomeTitle` and `lblHomeVersion` are now white and light grey-blue to keep contrast; `lblHomeVersion` `Width` changed from 160 to 90.
- **`Screen1.LoadingSpinnerColor`** is now navy; `ScreenContainer1.LayoutGap` changed from 16 to 12.
- **`MainContainer1`**: `LayoutAlignItems` changed from `Center` to `Stretch`, `LayoutGap` 8 and padding 16. `FooterContainer1.Height` changed from 75 to 44.
- **Container order**: header → nav bar → banner → main → footer. The server first appended the two new containers after the footer. Two follow-up pushes each moved one container into place, with a save between them.
- **`.github/agents/canvasCoauthoring.agent.md`**: added a gotcha. New controls are appended at the end of their parent, so reorder them one container per push, and never combine new controls with reordering.

### Removed

- **`Screen1` → `lblHomeDataCheck`**: the temporary coauthoring and SharePoint read test label from block 0.1.1-p01.

### Notes

- Studio crashed once during this block, after the first push and before the reorder. The server kept all the pushed changes; the re-sync matched the pushed YAML exactly. Later work uses smaller pushes.
- SharePoint: most of the 10 lists still have the import-assigned types in the app's schema. Yes/No, date and person columns read as Number, and choice columns read as text. Only `EhrmServices.ServiceLine_choice` is a Choice. Internal names stay `field_N` for now (the user's decision); canvas formulas will use display names.

## [0.1.1] - 2026-12-22

_Logged 2026-12-22 14:45 -05:00 (EST) - Post-v0.1.0 cleanup and Power Platform provisioning_

_Logged 2026-12-22 15:07 -05:00 (EST) - First live coauthoring block (read/write verification) and version-tracking rule_

_Logged 2026-12-22 15:28 -05:00 (EST) - Canvas app source unpacked with pac CLI and tracked; local canvas-artifact cleanup; docs re-versioned_

_Logged 2026-12-22 16:07 -05:00 (EST) - EhrmServices roster seeded from the service line leadership export; data model v0.1.1_

### Added

- **Service roster builder: `src/scripts/python/buildServiceRoster.py`.** It reads the raw, local-only export `src/sharePoint/v0.1.0_ServiceLineLeadership.xlsx` (194 rows) and applies curation rules keyed by service line and role title. The rules contain no names; names and emails are read from the export at build time. An unknown service/title pair stops the build, so every raw row must have a rule.
  - Output: `src/sharePoint/v0.1.1_ServiceLineLeadership.xlsx` (local-only), with four sheets: README, Roster, SourceRows (what happened to every raw row) and CleanupLog (41 entries, such as acting status, aliases, multi-person cells and name/email mismatches).
  - The hierarchy has 141 reporting units:
    - 40 top-level service lines (`SVC-001`…`SVC-040`), each with exactly one chief.
    - Second-level sections (`SVC-###-##`), each owned by its section manager and reporting to the chief.
    - Third-level sub-sections (`SVC-###-##-##`). Nurse Managers sit under their Chief Nurse, and PM&R therapy supervisors under Therapy Services.
    - Deputies and AOs are recorded as assistant managers (backups) of the chief. Associate chiefs who lead a section are both section owners and backups.
  - Required reporters: 48 units.
    - 39 top-level service lines.
    - The 8 Nursing Chief Nurse sections plus Sterile Processing.
    - Nursing Excellence, which is owned by the ADPCS.
    - The Nursing Services top row is the executive roll-up and is not required.
  - Omitted rows: support roles (PSAs, secretaries, executive assistant), vacant positions and one duplicate AO entry.
  - 48 rows are flagged `NeedsReview_bool` because their assignment was inferred (mostly Nurse Manager → Chief Nurse and therapy supervisor placement).
- `docs/project/v0.1.1_DecisionLog.md`: D-013, an owner-approved privacy exception for leadership work names and emails in the EhrmServices seed.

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
- **SharePoint data model v0.1.1 (`spModel.py`, `MODEL_VERSION` 0.1.0 → 0.1.1). `EhrmServices` is redefined as a reporting-unit hierarchy.**
  - `Title` now holds the unit name. Sub-units are titled "Service - Unit".
  - New columns:
    - `ServiceChiefName_text`, `ServiceChiefTitle_text`, `ServiceChiefEmail_text` (indexed), `ChiefIsActing_bool`
    - `AssistantManagerNames_text`, `AssistantManagerEmails_text`
    - `OrgLevel_num`, `ParentServiceKey_text` (indexed), `ReportsToEmail_text`, `ParentDepartment_text`
    - `ReportingRequired_bool`, `NeedsReview_bool`
  - The list is seeded with all 141 units through a new `service_rows()` function, which is wired into `seeded()`. It replaces the `SVC-000` sample row.
  - `validate()` now also rejects text values over 255 characters (except `_mtext`) and duplicate EhrmServices titles.
- `buildSharePointWorkbook.py`:
  - It now also rebuilds the leadership roster workbook.
  - README sheet: adds a "Service hierarchy" row; EhrmServices is listed under "Seeded lists"; the Person-column note tells you to fill the Person columns from the email columns.
  - OpenQuestions sheet, Q2: updated.
- Regenerated `src/sharePoint/v0.1.1_EHRMReadinessTracker_SharePointImport.xlsx`, `v0.1.1_EHRMReadinessTracker_schema.json` and `docs/data/v0.1.1_DataDictionary.md`. The v0.1.0 generated files were archived and removed.
- Data-dictionary links updated to v0.1.1 in `README.md`, `docs/architecture/v0.1.0_Architecture.md` and `docs/project/v0.1.1_ProjectConventions.md`.
- `docs/project/v0.1.1_OpenQuestions.md`: Q2 marked partly resolved.
- Privacy rule wording updated to reference D-013: `AGENTS.md` rule 6, `.github/instructions/sharepoint-data.instructions.md` (which also documents the hierarchy columns), `.gitignore` comment, and `src/sharePoint/README.md`.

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
