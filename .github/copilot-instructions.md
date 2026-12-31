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

## Canvas coauthoring safety (permanent rule)

Some Canvas Authoring MCP coauthoring operations, especially large `compile_canvas` pushes, often crash Power Apps Studio for the "578 EHRM Readiness Tracker" app. A crash loses any unsaved work. To limit the damage:

- Work in **small chunks**: one screen per push, or one focused change such as a data-source hookup, a single control group, or a formula fix. Never push several screens, or the whole app, at once.
- Before every push, ask the user to **Save** in Studio (Ctrl+S with focus inside the Studio frame). Ask again right after the user confirms the change appeared. Do not start the next screen or edit until the user confirms the save.
- Before each chunk, re-sync (`sync_canvas`) into a fresh local folder so you build on the latest saved state.
- After a crash: the user reopens the app in edit mode. Then reconnect, re-sync, diff against the last pushed folder, and re-apply only the lost chunk.
- Ask the user to **Publish** only at meaningful milestones, after a clean save.

Full procedure: [canvasCoauthoring.agent.md](agents/canvasCoauthoring.agent.md).

## Canvas coauthoring version tracking (permanent rule)

Every coauthoring **change block** that functionally changes the canvas app gets exactly **one patch version** (`0.1.1` → `0.1.2` → `0.1.3` …). A change block is one saved chunk: a screen, a control group, a data-source hookup or a formula fix. All four version records must agree before the next block starts:

| Record | Who updates it | How |
| --- | --- | --- |
| `VERSION` (repo root) | Agent | `pwsh src/scripts/pwsh/Update-ProjectVersion.ps1 -Part Patch -Title "<block summary>"` at the **start** of the block. This archives VERSION and CHANGELOG, writes the new version and opens the `## [X.Y.Z]` CHANGELOG section. |
| `CHANGELOG.md` | Agent | Under the new `## [X.Y.Z]` section, record every screen, control, formula, variable and data-source change in the block, by exact control and property name, with an America/New_York timestamp. |
| `App.OnStart` → `varAppVersion` | Agent | In the same push as the block's changes: `Set(varAppVersion, "X.Y.Z")`, using the bare version with no suffix. |
| `App.Description` (app settings) | **User only** | It is not exposed in the coauthoring YAML. The agent never edits it and does not need to prompt for it. The user verifies the pushed block and updates the leading `vX.Y.Z` of the description themselves before clicking Save or Publish in Studio. |

Order within a block:

1. Re-sync.
2. Bump VERSION and CHANGELOG.
3. Edit the YAML, including `varAppVersion`.
4. User saves.
5. Push.
6. Finish the CHANGELOG entry.
7. Tell the user the block's version number.
8. The user verifies the change, updates `App.Description`, and saves.

If a push fails or the user rejects the change, keep the same version for the retry; do not bump twice. Non-functional work, such as a read-only sync or schema inspection, gets no version bump. Commits still require the user's approval.

## Known gaps (do not invent answers)

See [docs/project/v0.1.23_OpenQuestions.md](../docs/project/v0.1.23_OpenQuestions.md): missing checklist item 2.2, service roster, cadence dates, SBAR trigger rules, RAG thresholds, permission model.
