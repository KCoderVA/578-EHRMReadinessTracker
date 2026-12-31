---
applyTo: "src/powerApps/**"
description: "Canvas app rules: camelCase names, delegation, patch patterns, accessibility, VA GCC environment."
---

# Canvas app (Power Fx)

- **Naming (camelCase):** variables `varCurrentPeriod`, `locIsDirty`; collections `colChecklistItems`; controls prefixed by type (`btnSubmit`, `galServices`, `lblTitle`, `txtStatusNotes`, `drpService`); screens `scrHome`, `scrCheckIn`, `scrExecutiveDashboard`; components `cmpHeader`.
- **Delegation:** filter on indexed text keys (`ServiceKey_text`, `PeriodKey_text`). Avoid non-delegable functions on lists that can exceed 500 rows (`EhrmChecklistResponses`, `EhrmAuditLog`).
- **Config-driven:** read wording, gates, thresholds and help text from `EhrmChecklistCatalog` and `EhrmAppConfig` at `App.OnStart`/`Concurrent`, not from literals.
- **Gated items** (3.1, 3.3, 3.4): disable input until `GateDate_date`, and show `GateNote_text`.
- **SBAR pop-up:** open when a response matches the item's `SbarTrigger_choice` or a workflow is rated Critical Risk; require all four SBAR fields before closing.
- **Writes:** use `Patch` with an explicit record, wrap in `IfError`, and write an `EhrmAuditLog` row for every submit, attest, review and SBAR action.
- **Attestation:** store the exact statement text from `EhrmAppConfig` with the submission.
- **Accessibility:** set `AccessibleLabel`, tab order and visible focus; do not rely on colour alone for RAG status.
- **Coauthoring crash safety:** live coauthoring pushes often crash Studio and lose unsaved work. Edit **one screen at a time**, in small pushes. Have the user Save before and after every push, and do not move on until they confirm. See "Canvas coauthoring safety" in [copilot-instructions.md](../copilot-instructions.md).
- **Coauthoring version tracking:** every functional change block gets one patch bump. The agent updates `VERSION` and `CHANGELOG.md` (with `Update-ProjectVersion.ps1 -Part Patch`) and sets `App.OnStart` to `Set(varAppVersion, "X.Y.Z")` in the same push. The user alone updates the leading `vX.Y.Z` in `App.Description` (not exposed in YAML) before saving or publishing. See "Canvas coauthoring version tracking" in [copilot-instructions.md](../copilot-instructions.md).
- **Exports and source:** save each export of this app under `src/powerApps/vX.Y.Z/` (local-only `.zip/` package and `.msapp/vX.Y.Z_578EHRMReadinessTracker.msapp`). Regenerate the tracked source with `pac canvas unpack` into `src/powerApps/vX.Y.Z/.unpacked/layoutSourceCode/` (`--layout SourceCode`), `layoutDefault/` and `layoutExperimental/` (`--layout Experimental`). Never hand-edit the unpacked files. Live edits go through coauthoring, then a fresh export and unpack. See [src/powerApps/README.md](../../src/powerApps/README.md).
