# 578 EHRM Readiness Tracker

Power Platform tool that replaces the Word-based **Hines Federal EHR Go-Live Readiness Checklist** with a self-contained submission, oversight and escalation system for the Edward Hines Jr. VA Hospital (578). About 50 service chiefs attest twice a month, starting **2027-01-04** (also the Federal EHR go-live date).

**Version:** `0.1.23` | **Status:** all 8 canvas screens built (app at 0.1.21, demonstrated 2026-12-30); SharePoint column types reported fixed (to verify); **check-ins are not yet saved to SharePoint and permissions are not set**; flows and Power BI not started. Next: [usability redesign, then saving](docs/architecture/v0.1.23_CanvasAppBuildPlan.md)

## What it does

- Service Chiefs complete a 19-item readiness checklist (Yes / In Progress / No / N/A plus counts, percentages and notes) and a Workflow Change Plan, then attest.
- Critical findings open a pop-up **SBAR** report routed to Executive Leadership.
- Executives review submissions, see which services have **not** attested, and get escalations.
- Every action is written to an audit log; Power BI provides facility-wide oversight.

## Components

| Component | Technology | Location |
|---|---|---|
| User interface | Canvas Power App | [src/powerApps/](src/powerApps/README.md) (one unpacked source folder per export; current [v0.1.21](src/powerApps/v0.1.21/README.md)) |
| Data and permissions | 10 SharePoint lists | [src/sharePoint/](src/sharePoint/), [data dictionary](docs/data/v0.1.1_DataDictionary.md) |
| Routing, reminders, escalation | Power Automate cloud flows | `src/powerAutomate/` (planned) |
| Executive reporting | Power BI | `src/analytics/` (planned) |
| Developer tooling | PowerShell, Python | [src/scripts/](src/scripts/) |
| Project documentation | Markdown | [docs/](docs/) |

Current state (app v0.1.21):

- **SharePoint:** the owner rebuilt all 10 lists, re-added them as app data sources and reports that retyping per the [import templates](src/sharePoint/listImports/README.md) is now complete. The v0.1.21 export predates that ([what it showed](src/powerApps/v0.1.21/v0.1.21_versionDifferences.md#4-data-sources-and-column-types)); live schemas still need verifying. Lists use `field_N` internal names behind their display names.
- **Canvas app (live, 0.1.21):** built through coauthoring (v0.1.9 to v0.1.20) plus manual Studio changes (v0.1.19, v0.1.21) in the VA GCC environment. Eight screens:
  - `scrHome`: role-aware home with navigation, go-live countdown and service cards. The role comes from `EhrmUserRoles` (first-time users are registered as Employee).
  - `scrCheckIn`: the 19-item checklist, read from `EhrmChecklistCatalog`, with answer buttons, values, notes and per-item report links.
  - `scrWorkflowPlan`: Workflow Change Plan gallery and an add/edit panel.
  - `scrAttest`: progress summary, RAG estimate and attestation.
  - `scrSbar`: SBAR escalation form and a list read from `EhrmSbarReports`.
  - `scrOversight`: executive summary tiles, non-attestation list and services gallery.
  - `scrAdmin` (App Owner and Super User): user-role management, one-click **Erase test data** and **Seed test data**, **Sync people from directory** (Office 365 Users), and a pop-up **service editor** to add, edit and deactivate services and their leadership.
  - `scrHelp`: help and about.
  - Some saves (check-in, SBAR submit, oversight) still write to local collections. Wiring them to SharePoint is the next phase; see the [build plan](docs/architecture/v0.1.23_CanvasAppBuildPlan.md).
  - The exported source is in [src/powerApps/v0.1.21](src/powerApps/v0.1.21/README.md). SBAR submit currently has formula errors.
- **Design:** the [canvas app design and build plan](docs/architecture/v0.1.23_CanvasAppBuildPlan.md) defines roles, permissions, all 11 screens, the To Do home and question-card redesign, SharePoint interactions, record integrity and the roadmap to go-live.
- **Not created yet:** the cloud flows and the Power BI report.

## Quick start (developers)

1. Open `.vscode/578_EHRMReadinessTracker.code-workspace` in VS Code.
2. Rebuild the SharePoint import workbook: `py -3.14 src\scripts\python\buildSharePointWorkbook.py`.
3. Build one import file per list (Person columns omitted): `py -3.14 src\scripts\python\buildListImportTemplates.py`.
4. Import each list into SharePoint (**New > List > From Excel**), then add the Person columns (see [src/sharePoint/listImports/README.md](src/sharePoint/listImports/README.md)).
5. Validate the repo before committing: `pwsh src/scripts/pwsh/Test-RepoHygiene.ps1`.

## Key documents

- [Project plan](docs/project/v0.1.23_ProjectPlan.md), [open questions](docs/project/v0.1.23_OpenQuestions.md), [conventions](docs/project/v0.1.1_ProjectConventions.md), [decision log](docs/project/v0.1.23_DecisionLog.md)
- [Architecture](docs/architecture/v0.1.23_Architecture.md), [canvas app design and build plan](docs/architecture/v0.1.23_CanvasAppBuildPlan.md)
- [v0.1.0 release notes](https://github.com/KCoderVA/578-EHRMReadinessTracker/releases/tag/v0.1.0) (release artifacts are rotated into the local archive after each release)
- [CHANGELOG](CHANGELOG.md), [AGENTS.md](AGENTS.md)

## Repositories and releases

- **Enterprise (source of truth):** `https://va.ghe.com/software/578-EHRMReadinessTracker` (default branch `main`).
- **Public mirror:** [github.com/KCoderVA/578-EHRMReadinessTracker](https://github.com/KCoderVA/578-EHRMReadinessTracker), refreshed after each release.
- Each release has a commit message, PR body and release notes in [docs/release-notes/](docs/release-notes/). A local-only release script commits on a `pr/release-vX.Y.Z` branch, merges the PR, tags and publishes the release, rotates the drafts and refreshes the public mirror.

## Ownership

Developer: Kyle Coder (Informatics Data Team). Stakeholder: facility executive sponsor. Licensed under Apache-2.0 ([LICENSE](LICENSE)).
