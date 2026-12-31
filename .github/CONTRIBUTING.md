# Contributing

Thanks for your interest in contributing to the **578 EHRM Readiness Tracker**.

This repository contains the source-controlled Microsoft Power Platform artifacts (canvas app, SharePoint data model, Power Automate flows, Power BI) for the tracker, along with documentation and developer tooling. Read [AGENTS.md](../AGENTS.md) and the [project conventions](../docs/project/v0.1.1_ProjectConventions.md) before changing anything.

## Before you start

- Read the project overview in [README.md](../README.md).
- Review the security policy in [SECURITY.md](SECURITY.md).
- If you are unsure whether a change is appropriate for this repo, open an Issue first.

## Repository layout

- [src/](../src/) — Power Platform source: `powerApps/` (canvas app), `sharePoint/` (generated import workbook + schema), `powerAutomate/` (flow designs), `analytics/` (Power BI + SQL), `scripts/` (PowerShell + Python tooling; `scripts/python/spModel.py` is the data-model source of truth)
- [docs/](../docs/) — public documentation (project plan, architecture, data dictionary, release notes)
- `assets/` — branding/images used by docs
- `tests/` — Python and manual test assets

Local-only (git-ignored): `dist/`, `tmp/`, `archive/`, `**/local/` (including `docs/local/`), raw canvas exports under `src/powerApps/` (`.msapp/`, `.zip/`, `.unzipped/`; the unpacked source in `.unpacked/` is tracked), and `docs/release-notes/releaseTemplates/`.

## Development workflow (Power Platform)

Because the Power Platform authoring experience is environment-backed, the repo workflow typically looks like:

1. Make changes in your Dev environment (preferably inside a Solution).
2. Export artifacts locally to `dist/release/` (git-ignored).
3. Unpack into reviewable source:
   - Canvas app → save the export under `src/powerApps/vX.Y.Z/.zip/` and `.msapp/vX.Y.Z_578EHRMReadinessTracker.msapp`, then unpack it into `src/powerApps/vX.Y.Z/.unpacked/` (`layoutSourceCode/`, `layoutDefault/`, `layoutExperimental/`) (see [src/powerApps/README.md](../src/powerApps/README.md))
   - Flow / solution exports → sanitized designs under `src/powerAutomate/` (raw exports stay in `src/powerAutomate/exports/`, git-ignored)
4. Review diffs and sanitize environment-specific values.
5. Update documentation and release notes.
6. Open a Pull Request.

VS Code tasks for the export/unpack workflow are defined in [.vscode/tasks.json](../.vscode/tasks.json).

## What not to commit

Do **not** commit:

- Secrets, credentials, tokens, connection strings, or PII
- Export artifacts (`.msapp`, Solution `.zip`) — keep under `dist/` or `src/powerApps/vX.Y.Z/.msapp|.zip/` (git-ignored)
- Local notes/snapshots under `docs/local/` and `archive/` (git-ignored)
- Local environment configuration or notes under any `local/` folder (git-ignored)
- Staff names or email addresses, or internal SharePoint/tenant URLs

## Versioning

- **Project release version** uses SemVer (`MAJOR.MINOR.PATCH`) and is tracked in [CHANGELOG.md](../CHANGELOG.md).
- **Component versions** (Canvas app, each flow) are tracked in the component README files under `src/`.

## Pull requests

- Use the PR template (see [PULL_REQUEST_TEMPLATE.md](PULL_REQUEST_TEMPLATE.md)).
- Include validation steps and note whether you ran `pac` export/unpack.
- Confirm you reviewed unpacked sources for environment-specific IDs/URLs/emails.
- Update [CHANGELOG.md](../CHANGELOG.md) and relevant docs when appropriate.

## Reporting security issues

Please do not open public issues for security vulnerabilities.
Use a GitHub Security Advisory (see [SECURITY.md](SECURITY.md)).
