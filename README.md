# 578 EHRM Readiness Tracker

Power Platform tool that replaces the Word-based **Hines Federal EHR Go-Live Readiness Checklist** with a self-contained submission, oversight and escalation system for the Edward Hines Jr. VA Hospital (578). About 50 service chiefs attest twice a month, starting **2027-01-04** (also the Federal EHR go-live date).

**Version:** `0.1.0` | **Status:** scaffold and data model (pre-build)

## What it does

- Service Chiefs complete a 19-item readiness checklist (Yes / In Progress / No / N/A plus counts, percentages and notes) and a Workflow Change Plan, then attest.
- Critical findings open a pop-up **SBAR** report routed to Executive Leadership.
- Executives review submissions, see which services have **not** attested, and get escalations.
- Every action is written to an audit log; Power BI provides facility-wide oversight.

## Components

| Component | Technology | Location |
|---|---|---|
| User interface | Canvas Power App | `src/powerApps/` (planned) |
| Data and permissions | 10 SharePoint lists | [src/sharePoint/](src/sharePoint/), [data dictionary](docs/data/v0.1.0_DataDictionary.md) |
| Routing, reminders, escalation | Power Automate cloud flows | `src/powerAutomate/` (planned) |
| Executive reporting | Power BI | `src/analytics/` (planned) |
| Developer tooling | PowerShell, Python | [src/scripts/](src/scripts/) |
| Project documentation | Markdown | [docs/](docs/) |

The canvas app, SharePoint lists, cloud flows and Power BI report have not been created yet. v0.1.0 provides the repository, the data model and the plan they will be built from.

## Quick start (developers)

1. Open `.vscode/578_EHRMReadinessTracker.code-workspace` in VS Code.
2. Rebuild the SharePoint import workbook: `py -3.14 src\scripts\python\buildSharePointWorkbook.py`.
3. Import each list sheet into SharePoint (see the workbook `README` sheet).
4. Validate the repo before committing: `pwsh src/scripts/pwsh/Test-RepoHygiene.ps1`.

## Key documents

- [Project plan](docs/project/v0.1.0_ProjectPlan.md), [open questions](docs/project/v0.1.0_OpenQuestions.md), [conventions](docs/project/v0.1.0_ProjectConventions.md), [decision log](docs/project/v0.1.0_DecisionLog.md)
- [Architecture](docs/architecture/v0.1.0_Architecture.md)
- [v0.1.0 release notes](docs/release-notes/v0.1.0_releaseNotes.md)
- [CHANGELOG](CHANGELOG.md), [AGENTS.md](AGENTS.md)

## Repositories and releases

- **Enterprise (source of truth):** `https://va.ghe.com/software/578-EHRMReadinessTracker` (default branch `main`).
- **Public mirror:** [github.com/KCoderVA/578-EHRMReadinessTracker](https://github.com/KCoderVA/578-EHRMReadinessTracker), refreshed after each release.
- Each release has a commit message, PR body and release notes in [docs/release-notes/](docs/release-notes/). A local-only release script commits on a `pr/release-vX.Y.Z` branch, merges the PR, tags and publishes the release, rotates the drafts and refreshes the public mirror.

## Ownership

Developer: Kyle Coder (Informatics Data Team). Stakeholder: facility executive sponsor. Licensed under Apache-2.0 ([LICENSE](LICENSE)).
