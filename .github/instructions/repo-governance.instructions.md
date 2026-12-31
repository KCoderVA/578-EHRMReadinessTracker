---
applyTo: "**"
description: "Repository governance: versioning, file naming, archive-before-change, root allowlist, changelog."
---

# Repository governance

Full rules: [docs/project/v0.1.1_ProjectConventions.md](../../docs/project/v0.1.1_ProjectConventions.md).

- `VERSION` is the single source of truth (SemVer). `CHANGELOG.md` follows Keep a Changelog with an `## [Unreleased]` section and timestamped (`America/New_York`) entries.
- **Archive before changing:** copy any pre-existing file you will modify, move or delete with `src/scripts/pwsh/Save-ArchiveCopy.ps1`. `archive/` is local-only.
- **File names:** directories camelCase; project documents and artifacts `vX.Y.Z_camelCaseName.ext` (re-version with `Rename-VersionedFile.ps1`). Fixed names: `README.md`, `CHANGELOG.md`, `LICENSE`, `VERSION`, `AGENTS.md`, `.gitignore`, `.gitattributes`, `.editorconfig`.
- **Root stays clean.** Only the fixed-name files above plus `.github/`, `.vscode/`, `assets/`, `docs/`, `src/`, `tests/` (and local `archive/`, `dist/`).
- **Local-only paths** (never link from committed docs): `archive/`, `dist/`, `**/local/`, `src/powerApps/vX.Y.Z/.msapp|.zip/`. The `pac canvas unpack` output in `src/powerApps/vX.Y.Z/.unpacked/` is tracked; regenerate it, never hand-edit it.
- Start a change set with `Update-ProjectVersion.ps1`; verify with `Test-RepoHygiene.ps1` before every commit.
- Never commit PHI, staff emails, secrets, or raw exports.
