---
applyTo: "docs/**,README.md,CHANGELOG.md"
description: "Documentation rules: version prefixes, verbose style, relative links, no local-only links."
---

# Documentation

- Project documents in `docs/` are version-prefixed (`vX.Y.Z_Title.md`). Exceptions: `docs/README.md` and the generated `docs/data/` dictionary keeps its prefix too.
- Be verbose and explicit: the owner prefers thorough documentation and a detailed CHANGELOG.
- Use relative links between committed files. Never link to local-only paths (`archive/`, `docs/local/`, `dist/`).
- Keep `README.md` status line (`**Version:** \`X.Y.Z\``) in sync with `VERSION`.
- Record decisions in `docs/project/vX.Y.Z_DecisionLog.md` and unresolved items in `docs/project/vX.Y.Z_OpenQuestions.md`.
