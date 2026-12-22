---
applyTo: "src/scripts/**"
description: "PowerShell and Python scripting rules: headers, paths, safety, environments."
---

# Scripts

- Every source file starts with the Apache 2.0 header: `Copyright 2026-12-22 Coder, Kyle J. (github.com/KCoderVA)`.
- **PowerShell** lives in `src/scripts/pwsh/` (repo tooling at the top level; `devEnvironment/`, `sharePoint/`, `powerPlatform/` for tasks). Compatible with Windows PowerShell 5.1 and PowerShell 7. Support `-WhatIf` for anything that writes. Never write outside the repository root.
- **Python** lives in `src/scripts/python/`. Use `py -3.14` (has `openpyxl`, `python-docx`). Create virtual environments on **local disk** (`%USERPROFILE%\.venvs\`), never on the S: share or OneDrive.
- Read source inputs in `docs/local/sourceFiles/` **read-only**. Write outputs only to `src/sharePoint/`, `docs/data/`, `dist/` or a `local/` folder.
- Generators must be deterministic: sorted keys and stable ordering.
- No secrets, tokens, tenant-specific credentials or staff emails in scripts. Environment IDs belong in git-ignored local config.
- Keep generated files version-prefixed (`vX.Y.Z_`).
