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
- **Template:** `src/powerApps/.msapp/` holds a copy of an unrelated Training App for reuse of layout and patterns. It is local-only (git-ignored). Do not edit it; export this project's own app as `vX.Y.Z_578EHRMReadinessTracker.msapp`.
