# Copilot instructions - 578 EHRM Readiness Tracker

Read [AGENTS.md](../AGENTS.md) first; it holds the project layout and the non-negotiable rules. Path-scoped rules are in [.github/instructions/](instructions/).

## Context

- Purpose: twice-monthly Service Chief attestation of Federal EHR go-live readiness (19 checklist items + Workflow Change Plan), SBAR escalation, executive oversight, audit trail, Power BI. First check-in and go-live: 2027-01-04.
- Stack: canvas Power App, SharePoint lists, Power Automate, Power BI, PowerShell and Python tooling. VA USGov (GCC) environment, standard connectors only.
- Source requirements: `docs/local/sourceFiles/` (local-only): Word checklist, draft list, `initialNotes.md`.

## Working style

- Verbose documentation and CHANGELOG entries; semantic version prefixes on artifacts (`v0.2.3_fileName`).
- camelCase for canvas variables, controls, components and directories.
- Change the SharePoint model only in `src/scripts/python/spModel.py`, then run `py -3.14 src\scripts\python\buildSharePointWorkbook.py`.
- Archive pre-existing files before modifying them; validate with `Test-RepoHygiene.ps1`.
- Ask before committing or pushing. Commit messages follow [commit_message-TEMPLATE.md](commit_message-TEMPLATE.md).
- Never include PHI, staff emails or secrets in any committed file.

## Known gaps (do not invent answers)

See [docs/project/v0.1.0_OpenQuestions.md](../docs/project/v0.1.0_OpenQuestions.md): missing checklist item 2.2, service roster, cadence dates, SBAR trigger rules, RAG thresholds, permission model.
