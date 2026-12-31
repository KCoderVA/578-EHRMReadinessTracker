# Changelog

All notable changes to this project are documented here. Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versioning: [SemVer](https://semver.org/). Entries are timestamped in America/New_York.

## [Unreleased]

## [0.1.23] - 2026-12-31

_Logged 2026-12-31 01:07 -05:00 (America/New_York) - Planning documents refresh after supervisor demo feedback_

### Changed

_Documentation only: no coauthoring push, so the canvas app stays at 0.1.21._

- Re-versioned five planning documents to v0.1.23: canvas app build plan (was v0.1.7), architecture, project plan (both were v0.1.0), open questions and decision log (both were v0.1.1). Links updated.
- Build plan: current checklist; new sections 1.1–1.9 (purpose, To Do home, question cards by type, navigation, central RAG settings, visuals and Power BI, in-app guidance, record integrity, SharePoint reads and writes by screen); new roadmap 9.0 with a go-live minimum; required users now levels 1 and 2.
- Project plan: milestone status, remaining schedule to go-live and updated risks.
- Decision log: added D-016 to D-022 from the owner's and supervisor's feedback.
- Open questions: updated 6 (RAG thresholds) and added 14–18 (derived statuses, required-reporter count, definition of delinquent, HR/privacy/records review, verification).
- Architecture: added record integrity and accountability design.
- README: status and current SharePoint state.
- Release files: added `docs/release-notes/v0.1.23_{commitMessage,pullRequest,releaseNotes}.md`; moved the v0.1.22 drafts to the local archive.

## [0.1.22] - 2026-12-31

_Logged 2026-12-31 00:14 -05:00 (America/New_York) - Capture v0.1.21 canvas export, archive v0.1.7 source, documentation refresh_

_Repository change set only: no coauthoring push, so the canvas app stays at 0.1.21._

### Added

- `src/powerApps/v0.1.21/`: the v0.1.21 export, downloaded from make.gov.powerapps.us on 2026-12-30 and unpacked with `pac canvas unpack` (pac 2.12.2) into `.unpacked/layoutSourceCode`, `layoutDefault` and `layoutExperimental`; plus `README.md` and `v0.1.21_versionDifferences.md`.
- Decision D-015: owner-approved exception to commit the owner's own work email where the v0.1.21 app formulas contain it.

### Changed

- `Test-RepoHygiene.ps1`: allows only the owner's own email, and only in the v0.1.21 `scrHome`/`scrAdmin` sources (D-015).
- Updated `README.md`, `src/README.md`, `src/powerApps/README.md`, `AGENTS.md` (rule 6 exception) and the canvas build plan (section 1) for the v0.1.21 export.

### Removed

- `src/powerApps/v0.1.7/` moved to the local archive; git history keeps its tracked files.

### Known issues (found in the v0.1.21 export)

- App checker reports formula errors: `btnSbarSubmit.OnSelect` (collection columns don't match; **SBAR submit does not work**), `drpSbarService.Default` and `ItemDisplayText`, `chkAttAttest.Default` (Boolean compared with Text), and one `galSbarReports` accessible label. It also reports 7 missing TabIndex values and delegation warnings.
- The cached list schemas show the column retyping is incomplete (see section 4 of `v0.1.21_versionDifferences.md`).

## [0.1.21] - 2026-12-30

_Logged 2026-12-30 23:01 -05:00 (America/New_York) - Manual Studio changes: self-registering role lookup, live SharePoint bindings, attest progress layout_

### Changed

_Made manually in Power Apps Studio by the app owner after the v0.1.20 push; saved and published as 0.1.21. Recorded from a coauthoring re-sync on 2026-12-30 23:00 -05:00. The repo has no export of this version yet._

- **`App.OnStart`** (reformatted; `varAppVersion` is now `"0.1.21"`):
  - `varDemoMode` is now `false`, so the app runs on live SharePoint data by default.
  - **Self-registering role lookup:** reads `Office365Users.MyProfileV2()` and looks the user up in `EhrmUserRoles` by `User_person.Email`. A returning user's row is refreshed (`Title`, `User_person`, `IsActive_bool`, `Notes_mtext`). A first-time user gets a new row with role **Employee**. `varUserRole` comes from `UserRole_choice.Value`.
  - Role flags: `varIsOwner` (App Owner), `varIsSuper` (Super User), `varIsExec` (Executive Leadership, Executive Support, App Owner) and `varIsReporter` (Service Chief, Assistant Manager, Super User, App Owner).
  - `colCatalog` now loads from the `EhrmChecklistCatalog` list. The hard-coded catalog table is kept as a comment, and the demo seed collections moved out of OnStart.
- **scrHome `OnVisible`:** re-derives `varUserRole` and the role flags from `EhrmUserRoles`. In demo mode it seeds the demo collections. It still contains an owner-only demo-mode override keyed to one sign-in (see Known issues).
- **scrAdmin `OnVisible`:** (re)builds the demo `colServices`, `colPeriods`, `colMyServices` and `colSubmissions` collections.
- **scrCheckIn:**
  - `OnVisible` resets `colResponses` (and `galChkItems`) when fewer than 18 items are answered.
  - `galChkItems` is bound to `EhrmChecklistCatalog`. `btnViewExternalReport` is renamed to `btnViewReport`; it shows only when `Instructions_hyperlink` is not blank and opens that link.
  - `Rectangle1` divider added.
- **scrAttest:**
  - `OnVisible` computes context variables `locYes`, `locProg`, `locNo`, `locNa`, `locOpen`, `locPct` and `locRag` (Green 90% or more, Yellow 70% or more, otherwise Red; RAG thresholds are still an open question).
  - New progress layout: `lblAttProgress`, `Container1`–`Container3`, `Label1`, `Label1_1`, `Rectangle2`, `Button2`, `Button2_1`.
  - `galAttItems.Items` is `SortByColumns(colCatalog, "ID", SortOrder.Ascending)`.
- **scrSbar:**
  - `drpSbarService.Items` falls back to `Choices(EhrmServices.ServiceLine_choice)` when `colMyServices` is empty.
  - The SBAR list gallery reads `EhrmSbarReports` directly, sorted by `field_1`.
  - `Rectangle3` divider added; several `AutoHeight` and `Size` adjustments.

### Known issues

- Default control names (`Container1`, `Label1`, `Button2`, `Rectangle1`–`3`) do not yet follow the camelCase prefix convention.
- The demo-mode override in scrHome and the `lblHomeUser` admin shortcut hard-code a sign-in. Replace them with an `EhrmUserRoles` role check before go-live, and strip them before any export is unpacked into the repo.
- `btnSbarSubmit` still writes to the `colSbarReports` collection, not to `EhrmSbarReports`.

## [0.1.20] - 2026-12-30

_Logged 2026-12-30 12:23 -05:00 (America/New_York) - scrAdmin service editor (add, edit, deactivate services and leadership)_

### Added

_Pushed 2026-12-30 12:26 -05:00 (America/New_York) and confirmed by re-sync. Not yet tested at runtime._

- **scrAdmin service editor pop-up** (`conSvcOverlay`, `conSvcCard`, `lblSvcHeading`, `conSvcScroll`, `conSvcFields`), visible to App Owner and Super User only:
  - Text inputs `txtSvcName`, `txtSvcKey` (read-only for existing services), `txtSvcLevel`, `txtSvcDept`, `txtSvcReports`, `txtSvcSort`, `txtSvcChiefTitle`, `txtSvcNotes`.
  - Comboboxes `cmbSvcLine`, `cmbSvcParent`, `cmbSvcChief` and `cmbSvcAsst` (directory search with `Office365Users.SearchUserV2`, 3 or more characters).
  - Yes/No dropdowns `drpSvcActing`, `drpSvcActive`, `drpSvcRequired`, `drpSvcReview`.
  - `btnSvcSave` (validates, then `Patch`es `EhrmServices` and keeps the name and email text columns in step with the person columns), `btnSvcCancel`, `lblSvcError`.
- **`btnAdmAddService`** (in new container `conAdmListBar`): opens the editor for a new service.

### Changed

- **`galAdmServices.OnSelect`:** opens the editor for the selected row; row labels forward clicks, and `lblAdmRowService` marks inactive services.
- **`App.OnStart`:** `varAppVersion` is now `"0.1.20"`.

Services are disabled with **Active = No**; there is no delete, so records that reference a service key are not orphaned. `ExecutiveSponsor_text` is not editable because it is a Number column in SharePoint.

## [0.1.19] - 2026-12-30

_Logged 2026-12-30 12:21 -05:00 (America/New_York) - Office 365 Users reconnect and admin shortcut fix (manual, in Studio)_

### Changed

_Made manually in Power Apps Studio; saved and published before 2026-12-30 12:19 -05:00._

- **Data connection `Office365Users`:** reconnected; `btnAdmSyncPeople` now fills `ServiceChief_person` and `AssistantManager_person`.
- **scrHome `lblHomeUser.OnSelect`:** completed the admin shortcut to `scrAdmin` (limited to the app owner's sign-in).
- **`App.OnStart`:** `varAppVersion` is now `"0.1.19"`.

## [0.1.18] - 2026-12-30

_Logged 2026-12-30 11:09 -05:00 (America/New_York) - scrAdmin test-data erase and seed buttons; Choice column fix_

### Added

- `scrAdmin`: container `conAdmData` (visible to App Owner / Super User) with:
  - `btnAdmErase`: deletes all rows in nine SharePoint lists (all except `EhrmServices`); first backs up the four setup lists into in-session collections `colBakCatalog`, `colBakPeriods`, `colBakRoles`, `colBakConfig`.
  - `btnAdmSeed`: restores empty setup lists (from backup, else placeholders) and creates test submissions, SBARs, workflow changes, checklist responses and audit rows.
  - `btnAdmSyncPeople`: looks up `ServiceChiefEmail_text` and `AssistantManagerEmails_text` with `Office365Users.SearchUserV2` (exact email/UPN match) and fills `ServiceChief_person` and `AssistantManager_person`.
  - `lblAdmDataStatus`: progress and result text (`varDataStatus`).
- Data source: `Office365Users` connector (added by the owner).

### Fixed

- `scrCheckIn.txtChkValue` (`Default`, `OnChange`, `Placeholder`, `Visible`): use `ValueKind_choice.Value` now that the column is a Choice type.

### Changed

- `App.OnStart`: `varAppVersion` is now `0.1.18`.

### Known issues

- The three new admin buttons are pushed but not yet run or tested.

## [0.1.17] - 2026-12-30

_Logged 2026-12-30 10:50 -05:00 (America/New_York) - Pre-demo formula fixes from full app re-check_

### Fixed

_Pushed 2026-12-30 10:52 -05:00 (America/New_York)._

- **`scrHome.OnVisible` (new):** sets `varNavSection` to `"home"`, so the Home navigation highlight no longer stays on the previously visited section.
- **`scrWorkflowPlan.OnVisible`:** `varNavSection` value corrected from `"checkin"` to `"checkIn"` (the comparison is case-sensitive).
- **scrCheckIn `drpChkService.OnChange`:** `varSelectedService` and `colResponses` are reset only when a different service is actually selected.
- **scrCheckIn `txtChkValue.OnChange`:** non-numeric input now shows a warning and stores a blank number instead of raising an error.

### Changed

- **`App.OnStart`:** `varAppVersion` is now `"0.1.17"`.

## [0.1.16] - 2026-12-30

_Logged 2026-12-30 10:40 -05:00 (America/New_York) - scrWorkflowPlan - Workflow Change Plan screen_

### Added

- **New screen `scrWorkflowPlan`** (after `scrAttest` in screen order), against the demo collection `colWorkflowChanges`:
  - Header: `btnWfpBack` (to `scrCheckIn`), `lblWfpTitle`, `lblWfpVersion`.
  - Form: `drpWfpService`, `drpWfpArea`, `txtWfpCurrent`, `txtWfpFuture`, `drpWfpRating`, `txtWfpOwner`, `dteWfpDue`, `btnWfpAdd` (disabled until both workflow descriptions are entered).
  - List: `lblWfpSummary` (counts by rating), `galWfpRows`, `btnWfpRowReady` (marks a row Ready).

### Changed

- **scrCheckIn `btnChkWorkflowPlan.OnSelect`:** opens `scrWorkflowPlan` instead of showing the placeholder message.
- **`App.OnStart`:** `varAppVersion` is now `"0.1.16"`.

## [0.1.15] - 2026-12-30

_Logged 2026-12-30 10:31 -05:00 (America/New_York) - scrHome role-based navigation, My services status list, current period banner_

### Added

- **scrHome, `MainContainer1`** (pushed 2026-12-30 10:34 ET):
  - `lblHomeMyServicesTitle` ("My services this period").
  - `galHomeMyServices` (`Items = colMyServices`) with `lblHomeRowService`, `lblHomeRowStatus` (submission status and RAG for the current period from `colSubmissions`, or "Not started") and `btnHomeRowOpen`.
  - `btnHomeRowOpen.OnSelect` sets `varSelectedService`, resets `colResponses` when the service changes, and navigates to `scrCheckIn`. `Visible = varIsReporter`.

### Changed

- **scrHome role-based navigation:** `Visible` set on `btnHomeNavCheckIn` (`varIsReporter`), `btnHomeNavSbar` (`varIsReporter || varIsExec`), `btnHomeNavOversight` (`varIsExec`) and `btnHomeNavAdmin` (`varIsOwner || varIsSuper || varDemoMode`).
- **scrHome `lblHomeBanner.Text`:** now shows the current reporting period (`varCurrentPeriod.PeriodLabel_text`).
- **scrHome `lblHomeIntro`:** shortened text; `Height` 96 to 72.
- **`App.OnStart`:** `varAppVersion` is now `"0.1.15"`.

## [0.1.14] - 2026-12-30

_Logged 2026-12-30 10:28 -05:00 (America/New_York) - scrAdmin demo role switcher and live service leadership list; admin navigation_

### Added

- **`scrAdmin`** (app administration, pushed by coauthoring).
  - `conAdmHeader` holds `btnAdmBack`, `lblAdmTitle` and `lblAdmVersion`.
  - `conAdmRole` holds `drpAdmRole`, a demo-only role switcher that sets `varUserRole` and the `varIsOwner`, `varIsSuper`, `varIsExec` and `varIsReporter` flags. `lblAdmRoleInfo` shows the resulting access.
  - `galAdmServices` lists the live `EhrmServices` SharePoint list: service, service line, chief (`ServiceChief_person`) and assistants (`AssistantManager_person`).

### Changed

- `App.OnStart`: `Set(varAppVersion, "0.1.14")`.
- `scrHome.btnHomeNavAdmin.OnSelect`: placeholder Notify replaced by `Navigate(scrAdmin, ScreenTransition.None)`.
- `_EditorState` ScreensOrder is now scrHome, scrCheckIn, scrAttest, scrSbar, scrOversight, scrAdmin, scrHelp.

## [0.1.13] - 2026-12-30

_Logged 2026-12-30 10:22 -05:00 (America/New_York) - scrOversight executive summary (demo data); oversight navigation_

### Added

- **`scrOversight`** (executive oversight, pushed by coauthoring).
  - `conOvsHeader` holds `btnOvsBack`, `lblOvsTitle` and `lblOvsVersion`.
  - `conOvsTiles` holds `lblOvsSubmitted`, `lblOvsOutstanding`, `lblOvsGreen`, `lblOvsYellow`, `lblOvsRed` and `lblOvsSbar`, counted for the open period.
  - `conOvsFilter` holds `drpOvsStatus` (All, Submitted, Draft, Not Started) and `btnOvsSbarQueue`, which opens `scrSbar`.
  - `galOvsServices` lists each service with status, rating, % Yes, submitted time and an SBAR flag (demo data).

### Changed

- `App.OnStart`: `Set(varAppVersion, "0.1.13")`.
- `scrHome.btnHomeNavOversight.OnSelect`: placeholder Notify replaced by `Navigate(scrOversight, ScreenTransition.None)`.
- `_EditorState` ScreensOrder is now scrHome, scrCheckIn, scrAttest, scrSbar, scrOversight, scrHelp.

## [0.1.12] - 2026-12-30

_Logged 2026-12-30 10:15 -05:00 (America/New_York) - scrSbar escalation form (demo data); SBAR navigation; SharePoint checklist catalog and View Report button (user)_

### Changed

- `App.OnStart`: `Set(varAppVersion, "0.1.12")`.
- `scrHome.btnHomeNavSbar.OnSelect`: placeholder Notify replaced by `Navigate(scrSbar, ScreenTransition.None)`.
- `scrAttest.btnAttSubmit.OnSelect`: a Red submission now navigates to `scrSbar`; others still go to `scrHome`.
- `scrAttest.galAttItems.Items`: sorts `colCatalog` by `ID` (was `SortOrder_num`), matching the check-in gallery.
- `_EditorState` ScreensOrder is now scrHome, scrCheckIn, scrAttest, scrSbar, scrHelp.

### Added

- **`scrSbar`** (SBAR escalations, pushed by coauthoring).
  - `conSbarHeader` holds `btnSbarBack`, `lblSbarTitle` and `lblSbarVersion`.
  - `conSbarForm` holds `drpSbarService`, `drpSbarSeverity` (Moderate, High, Showstopper), `txtSbarSituation`, `txtSbarBackground`, `txtSbarAssessment`, `txtSbarRecommendation` and `btnSbarSubmit`. The button stays disabled until all four S/B/A/R fields are filled, then collects into `colSbarReports` (demo data) and resets the fields.
  - `conSbarList` holds `lblSbarListTitle` and `galSbarReports`, newest first, with `lblSbarRowTitle`, `lblSbarRowMeta` and `lblSbarRowSituation`.

### Changed by the user in Studio

- `App.OnStart`: `colCatalog` is now loaded from the `EhrmChecklistCatalog` SharePoint list (`ClearCollect(colCatalog, EhrmChecklistCatalog)`). The hard-coded table is commented out.
- `scrCheckIn.galChkItems`:
  - `Items` sorts by `ID`.
  - `lblChkItemKey.Text` uses `ThisItem.Title`.
  - New `btnViewExternalReport` is visible when the list's `Instructions_hyperlink` is filled and launches that link.
- The `EhrmServices` and `EhrmUserRoles` lists gained their new columns, including person columns.

## [0.1.11] - 2026-12-30

_Logged 2026-12-30 08:48 -05:00 (America/New_York) - scrAttest review and attest screen (demo data); Continue to attest navigation_

### Added

- **`scrAttest`** (review and attest screen, pushed by coauthoring 2026-12-30 08:49 America/New_York). Size is `Width =Max(App.Width, App.MinScreenWidth)` and `Height =Max(App.Height, App.MinScreenHeight)`.
  - `scrAttest.OnVisible`:
    - Sets `varNavSection` to `"checkIn"` and calls `Reset(chkAttAttest)`.
    - Computes the context variables `locYes`, `locProg`, `locNo`, `locNa` and `locOpen` from `colResponses`.
    - `locPct` is Yes ÷ (Yes + In Progress + No).
    - `locRag` is Green at ≥ 90, Yellow at ≥ 70, otherwise Red, and "Not Rated" when nothing is answered. These **placeholder** thresholds wait on the RAG open question.
  - `conAttRoot` is the AutoLayout root.
    - `conAttHeader` holds `btnAttBack` (`Navigate(scrCheckIn)`), `lblAttTitle` and `lblAttVersion` (`varAppVersion`).
    - `conAttSummary` holds `lblAttCounts` (answer counts and % Yes) and a `conAttRag` badge whose fill is coloured by `locRag`, with `lblAttRag` inside it.
    - `galAttItems` lists the read-only answers with `lblAttItemKey`, `lblAttItemAnswer` and `lblAttItemText`.
    - `conAttActions` holds `chkAttAttest` (ModernCheckbox attestation statement), `lblAttHint` and `btnAttSubmit`.
  - `btnAttSubmit`:
    - `DisplayMode` stays disabled until `locOpen = 0` and `chkAttAttest.Checked`.
    - `OnSelect` patches the `colSubmissions` row for `PeriodKey|ServiceKey` with `SubmissionStatus_choice` "Submitted", `OverallRag_choice`, `PercentYes_num`, `SubmittedDateTime_dt = Now()` and `SbarRequired_bool = (locRag = "Red")`. It then shows Notify and navigates to `scrHome`.

### Changed

- `scrCheckIn.btnChkContinue.OnSelect`: the "coming in the next version" Notify placeholder is replaced by `Navigate(scrAttest, ScreenTransition.None)`.
- `App.OnStart`: `Set(varAppVersion, "0.1.11")`.
- `_EditorState` ScreensOrder is now scrHome, scrCheckIn, scrAttest, scrHelp.
- Kept the user's own Studio edits to `scrCheckIn` that the pre-block sync picked up: a font-size tweak and a classic `Button1` in `galChkItems`.

## [0.1.10] - 2026-12-30

_Logged 2026-12-30 08:03 -05:00 (America/New_York) - scrCheckIn screen (demo data) and home My check-in navigation_

### Added

- New canvas screen `scrCheckIn` (coauthoring block, pushed 2026-12-30 ~08:05 after the owner saved in Studio). It runs against the v0.1.9 demo collections:
  - `scrCheckIn.OnVisible` sets `varNavSection` to `"checkIn"`. The screen `Width`/`Height` use `Max(App.Width, App.MinScreenWidth)` / `Max(App.Height, App.MinScreenHeight)`.
  - `conChkRoot` is the vertical AutoLayout root.
  - `conChkHeader` holds `btnChkBack` (`Navigate(scrHome)`), `lblChkTitle` and `lblChkVersion`.
  - `conChkContext` holds:
    - `drpChkService` (ModernDropdown over `colMyServices`; `OnChange` sets `varSelectedService` and resets `colResponses`);
    - `lblChkPeriod` (period label and due date from `varCurrentPeriod`);
    - `lblChkProgress` ("N of 18 answered").
  - `galChkItems` (vertical Gallery over `colCatalog`, sorted by `SortOrder_num`) shows each item's key, section and text. Its template contains:
    - `btnChkYes`, `btnChkInProgress`, `btnChkNo` and `btnChkNa`, which `Patch` `colResponses.ResponseValue_choice`; the selected answer shows as a Primary button;
    - `txtChkValue` (ModernTextInput; visible only for Count, Percent or Text items), which writes to `NumericValue_num` or `StatusNotes_mtext`.
  - `conChkActions` holds:
    - `btnChkSaveDraft`, which patches the current `colSubmissions` row to `Draft` and shows a notification;
    - `btnChkWorkflowPlan` and `btnChkContinue`, which are placeholder notifications until their screens exist.
- `_EditorState` `ScreensOrder` is now `scrHome`, `scrCheckIn`, `scrHelp`.

### Changed

- `scrHome.btnHomeNavCheckIn.OnSelect` is now `Navigate(scrCheckIn, ScreenTransition.None)`; it was a placeholder notification.
- `App.OnStart`:
  - `Set(varAppVersion, "0.1.10")`.
  - `colResponses.NumericValue_num` is now seeded with `If(false, 0)`, a blank typed as a number, instead of `Blank()`. Without this the column is typed as Blank and `Patch` rejects numeric values.

## [0.1.9] - 2026-12-30

_Logged 2026-12-30 07:36 -05:00 (America/New_York) - App.OnStart foundation: theme, roles (demo switch), demo data collections_

### Changed

- Canvas app `App.OnStart` (coauthoring block; pushed after the owner saved in Studio). Builds the foundation the demo screens use, using local **demo data** until the rebuilt SharePoint lists are reconnected (build plan phase B swaps each `ClearCollect` source for its list):
  - `Set(varAppVersion, "0.1.9")`.
  - `varDemoMode` (true) and `varTheme`, a colour record: `navy`, `navyLight`, `background`, `surface`, `text`, `textMuted`, `border`, `green`/`greenLight`, `amber`/`amberLight`, `red`/`redLight`.
  - User and role: `varUserEmail`, `varUserName`, `varUserRole` (demo default `"App Owner"`), and the role booleans `varIsOwner`, `varIsSuper`, `varIsExec`, `varIsReporter` (build plan section 2.2 precedence).
  - `colCatalog`: the 18 checklist items (1.1–3.5; item 2.2 is still missing from the source form, OQ 1), with section, value kind and label, and the Workflow Change Plan flag.
  - `colServices`: 6 demo services (`SVC-DEMO-01`–`06`, no staff names). `colMyServices` holds the first 2; `varSelectedService` is the first.
  - `colPeriods`: 3 demo periods (closed, open, scheduled; dates are placeholders until OQ 3 is answered). `varCurrentPeriod` is the open period.
  - `colSubmissions` (6 demo rows with mixed status and RAG), `colSbarReports` (1 demo SBAR), `colWorkflowChanges` (2 demo workflows), and a blank `colResponses` row for each catalog item.

## [0.1.8] - 2026-12-30

_Logged 2026-12-30 06:45 -05:00 (America/New_York) - v0.1.7 canvas export unpacked into a per-version folder; differences documented. This is documentation and tooling only, with no canvas app change. `VERSION` 0.1.8 was opened by the v0.1.7 release script; the next coauthoring block bumps to 0.1.9._

### Added

- `src/powerApps/v0.1.7/`: the new per-version canvas folder. The owner exported the live app on 2026-12-30 and unpacked it.
  - `.zip/v0.1.7_578EHRMReadinessTracker_20261230105930.zip` and its extracted package, plus `.msapp/v0.1.7_578EHRMReadinessTracker.msapp`. Both stay local-only.
  - `.unpacked/layoutSourceCode/`, `layoutDefault/` and `layoutExperimental/` (91 files), which are tracked.
- `src/powerApps/v0.1.7/v0.1.7_versionDifferences.md`: the comparison of the v0.1.0 (blank) and v0.1.7 exports. It covers:
  - the summary table;
  - `App.OnStart` and `StartScreen`;
  - `Screen1` → `scrHome` and the new `scrHelp`, with control trees (26 leaf controls, 9 containers);
  - the 10 SharePoint data sources and the connection. A per-list column-type snapshot shows the lists still in their raw Excel-import state: only `ServiceLine_choice`, `SubmissionStatus_choice`, `OverallRag_choice` and `ReviewStatus_choice` typed as Choice, and no Person columns;
  - app settings: logo icon, navy tile, data row limit 500 → 2000;
  - control templates (`modernButton` 1.0.0, `modernText` 1.0.2);
  - a file-by-file hash comparison: 75 added, 5 removed, 14 changed, 2 unchanged. `layoutExperimental` is identical to `layoutDefault`.
- `src/powerApps/README.md` (new index): lists the version folders and links to the current one, so existing links keep working.
- `docs/project/v0.1.1_DecisionLog.md` **D-014**: one folder per canvas export (`src/powerApps/vX.Y.Z/`), all three unpack layouts tracked, `.msapp/` and `.zip/` local-only, older versions moved to the local archive. The owner approved tracking the SharePoint site URL and list GUIDs found in `Connections/`, `DataSources/` and `pkgs/TableDefinitions/`. A scan found no emails, names, or tenant, environment or app IDs.
- `docs/release-notes/v0.1.8_commitMessage.md`, `v0.1.8_pullRequest.md` and `v0.1.8_releaseNotes.md`: the release drafts for this change set, filled in from the templates the v0.1.7 release run created (logged 2026-12-30, America/New_York). Nothing has been committed, pushed or released yet.

### Changed

- `src/powerApps/v0.1.7/README.md`: rewritten for the v0.1.7 export. It covers:
  - the per-version folder layout;
  - what the export contains;
  - a privacy note;
  - the export and unpack steps for the three layouts;
  - archiving the previous version folder;
  - pack instructions.
- `.gitignore`: comment describes the per-version layout; added `src/powerApps/*/.zip/` and `src/powerApps/*/.unzipped/` (exports were already covered by `*.zip`/`*.msapp`). The owner's own reordering and `!src/powerApps/**/.msapp/` line are kept.
- `src/scripts/pwsh/ProjectTools.psm1` `Test-PrivatePath`: treats `src/powerApps/vX.Y.Z/.msapp|.zip|.unzipped/` as private, and allows the `.msapr` under `src/powerApps/vX.Y.Z/.unpacked/` (and the old flat `.unpacked/`).
- `.vscode/tasks.json`:
  - the unpack task now asks for the version and unpacks all three layouts into `src/powerApps/vX.Y.Z/.unpacked/`;
  - the pack task reads the versioned `layoutSourceCode` and writes `dist/release/vX.Y.Z_578EHRMReadinessTracker.msapp`;
  - the `msappFile` input was replaced by `appVersion`.
- `.vscode/settings.json`, `.vscode/578_EHRMReadinessTracker.code-workspace`: the search excludes now cover `src/powerApps/**/.msapp|.zip|.unzipped/`.
- `AGENTS.md`, `.github/CONTRIBUTING.md`, `.github/instructions/power-fx.instructions.md`, `.github/instructions/repo-governance.instructions.md`, `.github/agents/canvasCoauthoring.agent.md` (section 8), and `docs/project/v0.1.1_ProjectConventions.md`: describe the per-version export and unpack layout.
- `docs/architecture/v0.1.7_CanvasAppBuildPlan.md`:
  - section 1 links the v0.1.7 export and its differences document;
  - block E10 describes the per-version export.
- `README.md`: version `0.1.8` (in development); status line, components table and current state describe the v0.1.7 export and the column-type work in progress.
- `src/README.md`: `powerApps/` row describes the per-version folders.

### Removed

- `src/powerApps/.unpacked/` (the tracked v0.1.0 blank-app source) and the old `src/powerApps/README.md`. The owner moved them, with the v0.1.0 `.msapp`, `.zip` and `.unzipped` artifacts, to the local archive (`archive/src/powerApps/v0.1.x/v0.1.0/`). Git history keeps them.
- `docs/release-notes/v0.1.7_commitMessage.md`, `v0.1.7_pullRequest.md` and `v0.1.7_releaseNotes.md`: removed by the post-release rotation (`postEnterpriseCommitArchival.ps1`) at the end of the v0.1.7 release run. Copies are in the local `archive/docs/release-notes/`, and the content is published on the v0.1.7 release. v0.1.0 went through the same rotation.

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
