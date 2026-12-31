# AGENTS.md - 578 EHRM Readiness Tracker

Instructions for AI coding agents (Copilot, Claude, others). Detailed, path-scoped rules are in `.github/instructions/`; global rules are in `.github/copilot-instructions.md`.

## Project

Power Platform app (canvas app + SharePoint + Power Automate + Power BI) that digitizes the Federal EHR Go-Live Readiness Checklist for ~50 service chiefs at Edward Hines Jr. VA Hospital. Go-live and first attestation: 2027-01-04. Owner: Kyle Coder (@Kyle-Coder). Stakeholder: facility executive sponsor (named in local docs only).

## Layout

- `src/powerApps/` canvas app, one folder per export (`vX.Y.Z/`): `.unpacked/` (tracked `pac canvas unpack` source in `layoutSourceCode/`, `layoutDefault/`, `layoutExperimental/`; never hand-edit), the version's `README.md` and `vX.Y.Z_versionDifferences.md`, and local-only raw exports in `.msapp/` and `.zip/`. See `src/powerApps/README.md`.
- `src/sharePoint/` generated import workbook + schema JSON
- `src/powerAutomate/` flow designs and sanitized exports
- `src/analytics/` Power BI and SQL
- `src/scripts/pwsh/`, `src/scripts/python/` tooling (`spModel.py` is the data-model source of truth)
- `docs/` documentation (`docs/local/` is local-only; contains the source Word form and notes)
- `.github/`, `.vscode/` repo configuration

## Rules

1. **Archive before changing** any pre-existing file (`Save-ArchiveCopy.ps1`); `archive/` is local-only.
2. **Version everything:** `VERSION` is the source of truth; project docs and artifacts are `vX.Y.Z_camelCase.ext`; log every change in `CHANGELOG.md` with an America/New_York timestamp.
3. **camelCase** for directories and for canvas app variables, controls and components.
4. **SharePoint columns:** `PascalCaseName_typeSuffix` (<=32 chars), text keys instead of lookups. Edit `spModel.py` and regenerate; never hand-edit generated outputs.
5. **Keep the root clean:** only README, CHANGELOG, LICENSE, VERSION, AGENTS.md, .gitignore, .gitattributes, .editorconfig.
6. **Never commit** PHI, staff emails/names (exceptions: the generated `EhrmServices` leadership seed, D-013; the owner's own email in the v0.1.21 canvas source, D-015), secrets, raw exports, `.msapp`/`.zip`/`.pbix` artifacts, or `docs/local/`.
7. Every source file carries the Apache 2.0 header: `Copyright 2026-12-22 Coder, Kyle J. (github.com/KCoderVA)`.
8. Python virtual environments live on local disk (`%USERPROFILE%\.venvs\`), never on the S: share.
9. Run `pwsh src/scripts/pwsh/Test-RepoHygiene.ps1` before proposing a commit. Do not commit or push unless asked.

## Environment

VA USGov (GCC) Power Platform tenant; standard connectors only. Remote: `https://va.ghe.com/software/578-EHRMReadinessTracker` (default branch `main`).
