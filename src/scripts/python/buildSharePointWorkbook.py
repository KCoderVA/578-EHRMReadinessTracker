# Copyright 2026-12-22 Coder, Kyle J. (github.com/KCoderVA)
# Licensed under the Apache License, Version 2.0 (see LICENSE).
"""Build the SharePoint import workbook, schema JSON and data dictionary from spModel.py.

Run (Python 3.14 launcher has openpyxl):
    py -3.14 src\\scripts\\python\\buildSharePointWorkbook.py
"""
from __future__ import annotations

import json
import sys
from datetime import date
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.table import Table, TableStyleInfo

import buildServiceRoster
import spModel as m

ROOT = Path(__file__).resolve().parents[3]
V = m.MODEL_VERSION
OUT_XLSX = ROOT / "src" / "sharePoint" / f"v{V}_EHRMReadinessTracker_SharePointImport.xlsx"
OUT_JSON = ROOT / "src" / "sharePoint" / f"v{V}_EHRMReadinessTracker_schema.json"
OUT_MD = ROOT / "docs" / "data" / f"v{V}_DataDictionary.md"

HDR_FILL = PatternFill("solid", fgColor="1F3864")
HDR_FONT = Font(bold=True, color="FFFFFF")
WRAP = Alignment(wrap_text=True, vertical="top")


def style_header(ws, row=1):
    for c in ws[row]:
        c.fill, c.font, c.alignment = HDR_FILL, HDR_FONT, Alignment(wrap_text=True, vertical="center")


def simple_sheet(wb, title, header, rows, widths):
    ws = wb.create_sheet(title)
    ws.append(header)
    for r in rows:
        ws.append(r)
    style_header(ws)
    ws.freeze_panes = "A2"
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = WRAP
    return ws


def build():
    errs = m.validate()
    if errs:
        sys.exit("Model errors:\n" + "\n".join(errs))
    print(buildServiceRoster.write_workbook())
    wb = Workbook()
    wb.remove(wb.active)

    readme = [
        ["Purpose", "Import-ready data model for the 578 EHRM Readiness Tracker (10 SharePoint lists, one sheet each)."],
        ["Version", f"v{V} - generated {date.today():%Y-%m-%d} by src/scripts/python/buildSharePointWorkbook.py (do not hand-edit; edit spModel.py)."],
        ["How to import", "On the SharePoint site: New > List > From Excel. Upload this file, select the ONE table (tblXxx) for the list, set the list name to the sheet name, and map each column to the type in column 'Wizard import type' on the ColumnDictionary sheet. Repeat for each of the 10 sheets."],
        ["Naming", "Columns are PascalCaseName_typeSuffix (<=32 chars). Do not rename after import: SharePoint keeps the first name as the internal name used by Power Apps and Power Automate."],
        ["Choice columns", "Excel import cannot create Choice columns with a fixed value set. Import as single line of text, then convert to Choice and paste values from the Choices sheet (or run the provisioning script when added)."],
        ["Person columns", "Left blank on purpose. Import as Person or Group only if you populate valid accounts; otherwise add after import. On EhrmServices, fill ServiceChief_person and AssistantManagers_person from the matching *Email_text columns after import."],
        ["Service hierarchy", "EhrmServices holds one row per reporting unit. OrgLevel_num 1 = service line, 2 = section, 3 = sub-section; ParentServiceKey_text and ReportsToEmail_text point to the supervising unit and chief. ReportingRequired_bool marks the units that must attest. Rows with NeedsReview_bool = TRUE hold inferred assignments to confirm."],
        ["Lookups", "None. Text keys (ServiceKey_text, PeriodKey_text, ...) are used instead because they are delegable in Power Apps and import cleanly."],
        ["Sample rows", f"Rows tagged '{m.SAMPLE_TAG}' (or key SVC-000) exist only so the wizard detects column types. Delete them after import."],
        ["Seeded lists", f"EhrmServices ({len(m.service_rows())} units from the service line leadership export; see v{V}_ServiceLineLeadership.xlsx), EhrmChecklistCatalog (19 items), EhrmReportingPeriods (24 PROPOSED periods for 2027) and EhrmAppConfig are pre-filled."],
        ["After import", "Per ColumnDictionary 'Post-import action': enforce unique keys, index the flagged columns, set required, set item-level permissions on Submissions/Responses/Workflow/SBAR, lock the Audit log."],
        ["Open items", "See the OpenQuestions sheet."],
    ]
    simple_sheet(wb, "README", ["Topic", "Detail"], readme, [18, 130])

    simple_sheet(wb, "Lists", ["List", "Table", "Title column holds", "Purpose", "Expected volume", "Permissions"],
                 [[l.name, l.table, l.title_meaning, l.purpose, l.volume, l.permissions] for l in m.LISTS],
                 [24, 24, 34, 70, 20, 60])

    # Choices sheet: one column per choice set
    ws = wb.create_sheet("Choices")
    keys = list(m.CHOICES)
    for j, k in enumerate(keys, 1):
        ws.cell(1, j, k)
        for i, v in enumerate(m.CHOICES[k], 2):
            ws.cell(i, j, v)
        ws.column_dimensions[get_column_letter(j)].width = max(16, len(k) + 2)
    style_header(ws)
    ws.freeze_panes = "A2"
    choice_ref = {k: f"=Choices!${get_column_letter(j)}$2:${get_column_letter(j)}${len(m.CHOICES[k]) + 1}"
                  for j, k in enumerate(keys, 1)}

    dict_rows, schema = [], {"version": V, "lists": []}
    for lst in m.LISTS:
        ws = wb.create_sheet(lst.name[:31])
        headers = ["Title"] + [c.name for c in lst.cols]
        ws.append(headers)
        rows = m.rows_for(lst)
        for r in rows:
            ws.append([r.get(h) for h in headers])
        nrows = max(len(rows), 1)
        ref = f"A1:{get_column_letter(len(headers))}{nrows + 1}"
        tbl = Table(displayName=lst.table, ref=ref)
        tbl.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
        ws.add_table(tbl)
        ws.freeze_panes = "B2"
        ws.column_dimensions["A"].width = 34
        ws["A1"].comment = None
        for ci, c in enumerate(lst.cols, 2):
            letter = get_column_letter(ci)
            ws.column_dimensions[letter].width = 60 if c.suffix == "mtext" else 22
            fmt = m.TYPES[c.suffix][2]
            if fmt:
                for rr in range(2, 502):
                    ws[f"{letter}{rr}"].number_format = fmt
            rng = f"{letter}2:{letter}500"
            if c.suffix == "choice":
                dv = DataValidation(type="list", formula1=choice_ref[c.choices], allow_blank=True)
                ws.add_data_validation(dv); dv.add(rng)
            elif c.suffix == "bool":
                dv = DataValidation(type="list", formula1='"TRUE,FALSE"', allow_blank=True)
                ws.add_data_validation(dv); dv.add(rng)
        ldict = {"name": lst.name, "table": lst.table, "purpose": lst.purpose, "columns": []}
        dict_rows.append([lst.name, "Title", "Single line of text", "Single line of text", "Yes", "Yes", "", "",
                          lst.title_meaning, "Built-in column"])
        ldict["columns"].append({"name": "Title", "spType": "Single line of text", "required": True,
                                 "description": lst.title_meaning})
        for c in lst.cols:
            spt, wiz, _ = m.TYPES[c.suffix]
            if c.multi:
                spt += " (multiple)"
            chs = "; ".join(m.CHOICES[c.choices]) if c.choices else ""
            dict_rows.append([lst.name, c.name, spt, wiz, "Yes" if c.required else "No",
                              "Yes" if c.indexed else "No", chs, c.default or "", c.desc, c.action])
            ldict["columns"].append({"name": c.name, "spType": spt, "required": c.required, "indexed": c.indexed,
                                     "choices": m.CHOICES[c.choices] if c.choices else None,
                                     "default": c.default, "description": c.desc, "postImport": c.action})
        schema["lists"].append(ldict)

    simple_sheet(wb, "ColumnDictionary",
                 ["List", "Column", "SharePoint type", "Wizard import type", "Required", "Indexed",
                  "Choices", "Default", "Description", "Post-import action"],
                 dict_rows, [24, 32, 24, 30, 10, 10, 50, 14, 60, 36])

    simple_sheet(wb, "ChangesFromDraft", ["#", "Draft issue", "Resolution"], [
        [1, "One flat list mixed checklist answers and workflow rows (RecordType), leaving most cells empty.", "Split into 10 normalized lists (Submissions, ChecklistResponses, WorkflowChanges, SbarReports, ...)."],
        [2, "Column names were untyped.", "Adopted PascalCaseName_typeSuffix naming (<=32 chars)."],
        [3, "Item 3.4 gate was January 11.", "Source says 'after January 11', so GateDate is 2027-01-12."],
        [4, "ValueType 'None' was a literal string.", "Kept as an explicit choice value 'None' in ValueKind."],
        [5, "No audit, SBAR, roster, period or config tables.", "Added EhrmAuditLog, EhrmSbarReports, EhrmServices, EhrmUserRoles, EhrmReportingPeriods, EhrmAppConfig."],
        [6, "Placeholders '[insert link]' and '[make a link to SBAR]'.", "Moved to DataSourceUrl_url (blank) and an SBAR trigger rule; item 2.6 reworded to 'through SBAR'."],
    ], [5, 70, 90])

    simple_sheet(wb, "OpenQuestions", ["#", "Question", "Owner", "Impact"], [
        [1, "Source checklist skips item 2.2. Was an item removed or is it missing?", "Project stakeholder", "Catalog numbering"],
        [2, "Service roster seeded from the service line leadership export. Confirm rows flagged NeedsReview_bool (inferred Nurse Manager and therapy assignments) and which units must attest.", "Project stakeholder", "EhrmServices seed"],
        [3, "Confirm twice-monthly cadence and due dates (24 periods proposed: 4th and 19th, due +6 days).", "Project stakeholder", "EhrmReportingPeriods"],
        [4, "Data-source links for items 1.1-1.4, 3.1-3.3, 3.5.", "Data owners", "DataSourceUrl_url"],
        [5, "SBAR trigger rules (item 2.6 vs any Critical Risk workflow vs manual).", "Project stakeholder", "SbarTrigger_choice, flows"],
        [6, "RAG roll-up thresholds (70/90 proposed).", "Executive team", "OverallRag_choice"],
        [7, "Permission model: item-level vs list-level, and who sees which service.", "App Owner / Executives", "SharePoint permissions"],
        [8, "Workflow area choice values.", "Project stakeholder", "WorkflowArea choices"],
    ], [5, 90, 24, 30])

    OUT_XLSX.parent.mkdir(parents=True, exist_ok=True)
    wb.save(OUT_XLSX)
    OUT_JSON.write_text(json.dumps(schema, indent=2), encoding="utf-8")

    md = [f"# Data Dictionary (v{V})", "",
          "Generated by `src/scripts/python/buildSharePointWorkbook.py` from `spModel.py`. Do not hand-edit.", ""]
    for l in schema["lists"]:
        src = next(x for x in m.LISTS if x.name == l["name"])
        md += [f"## {l['name']}", "", l["purpose"], "", f"- Excel table: `{l['table']}`",
               f"- Volume: {src.volume}", f"- Permissions: {src.permissions}", "",
               "| Column | Type | Req | Idx | Choices / default | Description |", "|---|---|---|---|---|---|"]
        for c in l["columns"]:
            extra = "; ".join(c.get("choices") or []) or ""
            if c.get("default"):
                extra += f" (default {c['default']})"
            md.append(f"| `{c['name']}` | {c['spType']} | {'Y' if c['required'] else ''} | "
                      f"{'Y' if c.get('indexed') else ''} | {extra} | {c['description']} |")
        md.append("")
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(md), encoding="utf-8")
    n_cols = sum(len(l["columns"]) for l in schema["lists"])
    print(f"OK: {len(m.LISTS)} lists, {n_cols} columns, {len(m.CHOICES)} choice sets")
    print(OUT_XLSX)


if __name__ == "__main__":
    build()
