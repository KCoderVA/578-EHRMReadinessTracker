---
applyTo: "src/powerAutomate/**"
description: "Power Automate flow rules: standard connectors, naming, error handling, idempotency, no hard-coded people."
---

# Power Automate flows

Planned flows: submission routing/creation, reminders, escalation of non-attestation to executives, SBAR notification, audit logging.

- **Standard connectors only:** SharePoint, Office 365 Outlook, Office 365 Users, Microsoft Teams, Approvals and the Power Apps (V2) trigger. No HTTP triggers or premium connectors (VA USGov environment).
- **Naming:** `Ehrm-NN-Purpose`, for example `Ehrm-01-CreatePeriodSubmissions`. A flow called from Power Apps is referenced without hyphens (`Ehrm04SubmitCheckIn`).
- Use **connection references**, owned by a service or shared account where policy allows.
- **Structure:** `Scope` blocks for Try / Catch (run after *has failed* or *timed out*) / Finally. The Catch block notifies the owner with the run URL and writes an `EhrmAuditLog` row.
- **Idempotency:** look up by `SubmissionKey_text` (PeriodKey|ServiceKey) before creating. Never create duplicates on retry.
- **No hard-coded people:** take recipients from `EhrmUserRoles` or the item. Executive alerts go to a role/group, not individual addresses.
- Timing rules (reminder and escalation offsets) come from `EhrmAppConfig`, not from the flow.
- Write UTC (`utcNow()`) into Date-and-time columns.
- **Exports:** flow packages contain internal identifiers. Keep them in `src/powerAutomate/exports/` (git-ignored) unless sanitized. Commit design notes and message templates instead.
