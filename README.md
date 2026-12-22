# 578 EHRM Readiness Tracker

Power Platform tool that replaces the Word-based **Hines Federal EHR Go-Live Readiness Checklist** with a self-contained submission, oversight and escalation system for the Edward Hines Jr. VA Hospital (578). About 50 service chiefs attest twice a month, starting **2027-01-04** (also the Federal EHR go-live date).

**Version:** `0.1.7` | **Status:** canvas app shell live (home and help screens); SharePoint list rebuild pending; full build plan written

## What it does

- Service Chiefs complete a 19-item readiness checklist (Yes / In Progress / No / N/A plus counts, percentages and notes) and a Workflow Change Plan, then attest.
- Critical findings open a pop-up **SBAR** report routed to Executive Leadership.
- Executives review submissions, see which services have **not** attested, and get escalations.
- Every action is written to an audit log; Power BI provides facility-wide oversight.

## Components

| Component | Technology | Location |
|---|---|---|
| User interface | Canvas Power App | [src/powerApps/](src/powerApps/README.md) (unpacked source) |
| Data and permissions | 10 SharePoint lists | [src/sharePoint/](src/sharePoint/), [data dictionary](docs/data/v0.1.1_DataDictionary.md) |
| Routing, reminders, escalation | Power Automate cloud flows | `src/powerAutomate/` (planned) |
| Executive reporting | Power BI | `src/analytics/` (planned) |
| Developer tooling | PowerShell, Python | [src/scripts/](src/scripts/) |
| Project documentation | Markdown | [docs/](docs/) |

Current state (v0.1.7):

- **SharePoint:** the 10 lists were imported from the v0.1.1 workbook, but most columns came in with the wrong types and `field_N` internal names. The owner will rebuild them from the per-list import templates (`buildListImportTemplates.py`, see [src/sharePoint/listImports/](src/sharePoint/listImports/README.md)) and add the 8 Person columns by hand.
- **Canvas app (live, v0.1.7):** built through coauthoring in the VA GCC environment. It has two static screens that don't read SharePoint yet:
  - `scrHome`: navy header with signed-in user, role-neutral navigation bar, go-live countdown banner, welcome text and footer;
  - `scrHelp`: help and about screen (purpose, checklist, Workflow Change Plan, SBAR, contact).
  - The tracked unpacked source is still the blank v0.1.0 export; a new export and unpack is pending.
- **Design:** the [canvas app design and build plan](docs/architecture/v0.1.7_CanvasAppBuildPlan.md) defines roles, permissions, all 11 screens, the check-in lifecycle and the block-by-block roadmap.
- **Not created yet:** the cloud flows and the Power BI report.

## Quick start (developers)

1. Open `.vscode/578_EHRMReadinessTracker.code-workspace` in VS Code.
2. Rebuild the SharePoint import workbook: `py -3.14 src\scripts\python\buildSharePointWorkbook.py`.
3. Build one import file per list (Person columns omitted): `py -3.14 src\scripts\python\buildListImportTemplates.py`.
4. Import each list into SharePoint (**New > List > From Excel**), then add the Person columns (see [src/sharePoint/listImports/README.md](src/sharePoint/listImports/README.md)).
5. Validate the repo before committing: `pwsh src/scripts/pwsh/Test-RepoHygiene.ps1`.

## Key documents

- [Project plan](docs/project/v0.1.0_ProjectPlan.md), [open questions](docs/project/v0.1.1_OpenQuestions.md), [conventions](docs/project/v0.1.1_ProjectConventions.md), [decision log](docs/project/v0.1.1_DecisionLog.md)
- [Architecture](docs/architecture/v0.1.0_Architecture.md), [canvas app design and build plan](docs/architecture/v0.1.7_CanvasAppBuildPlan.md)
- [v0.1.0 release notes](https://github.com/KCoderVA/578-EHRMReadinessTracker/releases/tag/v0.1.0) (release artifacts are rotated into the local archive after each release)
- [CHANGELOG](CHANGELOG.md), [AGENTS.md](AGENTS.md)

## Repositories and releases

- **Enterprise (source of truth):** `https://va.ghe.com/software/578-EHRMReadinessTracker` (default branch `main`).
- **Public mirror:** [github.com/KCoderVA/578-EHRMReadinessTracker](https://github.com/KCoderVA/578-EHRMReadinessTracker), refreshed after each release.
- Each release has a commit message, PR body and release notes in [docs/release-notes/](docs/release-notes/). A local-only release script commits on a `pr/release-vX.Y.Z` branch, merges the PR, tags and publishes the release, rotates the drafts and refreshes the public mirror.

## Ownership

Developer: Kyle Coder (Informatics Data Team). Stakeholder: facility executive sponsor. Licensed under Apache-2.0 ([LICENSE](LICENSE)).
