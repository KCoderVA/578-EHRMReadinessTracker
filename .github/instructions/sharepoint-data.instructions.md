---
applyTo: "src/sharePoint/**,src/scripts/python/sp*.py,src/scripts/python/buildSharePoint*.py,docs/data/**"
description: "SharePoint list and import-workbook rules: typed column names, text keys, generated artifacts."
---

# SharePoint lists and import workbook

**Source of truth:** `src/scripts/python/spModel.py`. The workbook, schema JSON and `docs/data/vX.Y.Z_DataDictionary.md` are **generated** by `buildSharePointWorkbook.py` (`py -3.14`). Never hand-edit generated files; change the model and rebuild.

- **Column names:** `PascalCaseName_typeSuffix`, at most 32 characters. Suffixes: `text`, `mtext`, `num`, `bool`, `date`, `dt`, `choice`, `person`, `url`. `Title` is the built-in column and holds the list's readable key.
- SharePoint keeps the **first** name as the internal name. Never rename a column after import; add a new one and migrate.
- **No Lookup columns.** Relate lists with text keys (`ServiceKey_text`, `PeriodKey_text`, `SubmissionKey_text`) because they are delegable and import cleanly.
- Lists: `EhrmServices`, `EhrmUserRoles`, `EhrmReportingPeriods`, `EhrmChecklistCatalog`, `EhrmSubmissions`, `EhrmChecklistResponses`, `EhrmWorkflowChanges`, `EhrmSbarReports`, `EhrmAuditLog`, `EhrmAppConfig`.
- One Excel **table** (`tblXxx`) per list sheet. Sample rows are tagged `SAMPLE-DELETE-AFTER-IMPORT` / `SVC-000`.
- Excel import cannot set Choice values or Person columns: convert after import and paste values from the `Choices` sheet.
- Soft delete with `IsActive_bool`. Never delete rows that have history. `EhrmAuditLog` is append-only.
- Store timestamps in UTC from flows; the app displays Eastern time.
- Never commit staff emails, names of real staff, or PHI. Use role names. The import workbook is sanitized and is the only `.xlsx` that is committed (see `.gitignore`).
- Bump the model version (`MODEL_VERSION` in `spModel.py`) for each schema change and record it in `CHANGELOG.md`.
