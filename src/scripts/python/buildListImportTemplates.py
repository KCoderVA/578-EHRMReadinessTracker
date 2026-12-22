# Copyright 2026-12-22 Coder, Kyle J. (github.com/KCoderVA)
# Licensed under the Apache License, Version 2.0 (see LICENSE).
"""Build one import-ready Excel file per SharePoint list for "New > List > From Excel".

Self-contained: reads the generated combined import workbook (data + ColumnDictionary)
instead of spModel.py, so the populated service roster and seeds carry over unchanged.

What it does for each of the 10 list sheets:
  * keeps only the rows inside the sheet's Excel table (blank rows are dropped);
  * omits every ``*_person`` column (the SharePoint Excel import cannot create
    Person or Group columns; they are listed in the generated README for manual add);
  * keeps e-mail columns (``*Email_text`` / ``*Emails_text``) as plain text;
  * coerces each cell to a real Excel type from the column suffix (bool, date,
    date-time, number, text) so the import wizard proposes the right column type;
  * guarantees the first data row has a value in every column. If the first real row
    has blanks, a fully populated ``SAMPLE-DELETE-AFTER-IMPORT`` row is prepended;
  * writes a single table (``tblXxx``) plus an ``ImportGuide`` sheet with the type map.

It also writes ``listImports/README.md`` (manual Person columns, Choice values, steps).

Run (Python 3.14 launcher has openpyxl):
    py -3.14 src\\scripts\\python\\buildListImportTemplates.py
    py -3.14 src\\scripts\\python\\buildListImportTemplates.py --source <combined.xlsx> --version 0.1.3
"""
from __future__ import annotations

import argparse
import re
import sys
from datetime import date, datetime
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo

ROOT = Path(__file__).resolve().parents[3]
SP_DIR = ROOT / "src" / "sharePoint"
OUT_DIR = SP_DIR / "listImports"
SAMPLE = "SAMPLE-DELETE-AFTER-IMPORT"
SAMPLE_DATE = datetime(2027, 1, 4)
SAMPLE_DT = datetime(2027, 1, 4, 8, 0)

LIST_ORDER = [
    "EhrmServices", "EhrmUserRoles", "EhrmReportingPeriods", "EhrmChecklistCatalog",
    "EhrmSubmissions", "EhrmChecklistResponses", "EhrmWorkflowChanges",
    "EhrmSbarReports", "EhrmAuditLog", "EhrmAppConfig",
]

# Suffix -> (wizard column type, Excel number format or None)
WIZARD_TYPES = {
    "text": ("Single line of text", None),
    "mtext": ("Multiple lines of text", None),
    "num": ("Number", "0"),
    "bool": ("Yes/No", None),
    "date": ("Date and time (date only)", "yyyy-mm-dd"),
    "dt": ("Date and time (include time)", "yyyy-mm-dd hh:mm"),
    "choice": ("Choice (or Single line of text, then convert)", None),
    "url": ("Hyperlink", None),
}

HDR_FILL = PatternFill("solid", fgColor="1F3864")
HDR_FONT = Font(bold=True, color="FFFFFF")


def suffix(col: str) -> str:
    if col == "Title":
        return "text"
    return col.rsplit("_", 1)[-1] if "_" in col else "text"


def is_blank(v) -> bool:
    return v is None or (isinstance(v, str) and not v.strip())


def to_bool(v):
    if isinstance(v, bool):
        return v
    if isinstance(v, (int, float)):
        return bool(v)
    s = str(v).strip().lower()
    if s in {"true", "yes", "y", "1"}:
        return True
    if s in {"false", "no", "n", "0"}:
        return False
    raise ValueError(f"not a boolean: {v!r}")


def to_datetime(v):
    if isinstance(v, datetime):
        return v
    if isinstance(v, date):
        return datetime(v.year, v.month, v.day)
    s = str(v).strip().replace("T", " ")
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%Y-%m-%d", "%m/%d/%Y %H:%M", "%m/%d/%Y"):
        try:
            return datetime.strptime(s, fmt)
        except ValueError:
            pass
    raise ValueError(f"not a date: {v!r}")


def to_number(v):
    if isinstance(v, bool):
        return int(v)
    if isinstance(v, (int, float)):
        return v
    f = float(str(v).strip().replace(",", ""))
    return int(f) if f.is_integer() else f


def coerce(col: str, v):
    """Return v as the Excel type implied by the column suffix (None stays None)."""
    if is_blank(v):
        return None
    kind = suffix(col)
    try:
        if kind == "bool":
            return to_bool(v)
        if kind == "date":
            d = to_datetime(v)
            return datetime(d.year, d.month, d.day)
        if kind == "dt":
            return to_datetime(v)
        if kind == "num":
            return to_number(v)
    except ValueError as exc:
        raise SystemExit(f"Column {col}: {exc}") from exc
    return str(v) if not isinstance(v, str) else v


def sample_value(col: str, choices: dict[str, list[str]]):
    kind = suffix(col)
    if kind == "bool":
        return False
    if kind == "date":
        return SAMPLE_DATE
    if kind == "dt":
        return SAMPLE_DT
    if kind == "num":
        return 0
    if kind == "url":
        return "https://www.va.gov"
    if kind == "choice":
        opts = choices.get(col) or []
        return opts[0] if opts else SAMPLE
    if col.endswith("Email_text") or col.endswith("Emails_text"):
        return "sample@example.invalid"
    if col.endswith("Key_text"):
        return "SAMPLE-000"
    return SAMPLE


def newest_source() -> Path:
    def ver(p: Path):
        m = re.match(r"v(\d+)\.(\d+)\.(\d+)_", p.name)
        return tuple(int(x) for x in m.groups()) if m else (0, 0, 0)
    found = sorted(SP_DIR.glob("v*_EHRMReadinessTracker_SharePointImport.xlsx"), key=ver)
    if not found:
        raise SystemExit(f"No combined import workbook found in {SP_DIR}")
    return found[-1]


def read_dictionary(wb) -> dict[tuple[str, str], dict]:
    ws = wb["ColumnDictionary"]
    rows = ws.iter_rows(values_only=True)
    hdr = [str(h) for h in next(rows)]
    out = {}
    for r in rows:
        if not r or not r[0]:
            continue
        rec = dict(zip(hdr, r))
        out[(rec["List"], rec["Column"])] = rec
    return out


def read_list(wb, name: str):
    ws = wb[name]
    if not ws.tables:
        raise SystemExit(f"Sheet {name} has no Excel table")
    tname, tbl = next(iter(ws.tables.items()))
    ref = tbl if isinstance(tbl, str) else tbl.ref
    rows = [list(r) for r in ws[ref]]
    header = [c.value for c in rows[0]]
    data = [[c.value for c in r] for r in rows[1:]]
    data = [r for r in data if not all(is_blank(v) for v in r)]
    return tname, header, data


def build_list(name, tname, header, data, dictionary, version, out_dir):
    keep = [i for i, h in enumerate(header) if not str(h).endswith("_person")]
    cols = [header[i] for i in keep]
    choices = {
        c: [s.strip() for s in str(dictionary.get((name, c), {}).get("Choices") or "").split(";") if s.strip()]
        for c in cols if suffix(c) == "choice"
    }
    rows = [[coerce(cols[j], r[i]) for j, i in enumerate(keep)] for r in data]

    sample_added = False
    if not rows or any(v is None for v in rows[0]):
        is_sample = rows and any(isinstance(v, str) and ("SAMPLE" in v or v.endswith("-000")) for v in rows[0])
        if is_sample:
            rows[0] = [v if v is not None else sample_value(c, choices) for c, v in zip(cols, rows[0])]
        else:
            rows.insert(0, [sample_value(c, choices) for c in cols])
            rows[0][0] = SAMPLE
            sample_added = True

    wb = Workbook()
    ws = wb.active
    ws.title = name
    ws.append(cols)
    for r in rows:
        ws.append(r)
    for j, c in enumerate(cols, start=1):
        fmt = WIZARD_TYPES[suffix(c)][1]
        if fmt:
            for i in range(2, len(rows) + 2):
                ws.cell(row=i, column=j).number_format = fmt
        ws.column_dimensions[get_column_letter(j)].width = max(12, min(45, len(c) + 4))
    ref = f"A1:{get_column_letter(len(cols))}{len(rows) + 1}"
    table = Table(displayName=tname, ref=ref)
    table.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
    ws.add_table(table)
    ws.freeze_panes = "A2"

    guide = wb.create_sheet("ImportGuide")
    guide.append(["Column", "Choose this type in the import wizard", "Required", "Choices", "Description"])
    for c in cols:
        d = dictionary.get((name, c), {})
        guide.append([c, WIZARD_TYPES[suffix(c)][0], d.get("Required") or "", "; ".join(choices.get(c, [])), d.get("Description") or ""])
    for cell in guide[1]:
        cell.fill, cell.font = HDR_FILL, HDR_FONT
    for col, w in zip("ABCDE", (32, 44, 10, 60, 80)):
        guide.column_dimensions[col].width = w
    for row in guide.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(wrap_text=True, vertical="top")

    out = out_dir / f"v{version}_{name}.xlsx"
    wb.save(out)
    omitted = [header[i] for i in range(len(header)) if i not in keep]
    return {
        "name": name, "file": out.name, "table": tname, "cols": cols, "rows": len(rows),
        "sample_added": sample_added, "omitted": omitted, "choices": choices,
    }


PERSON_FILL_FROM = {
    ("EhrmServices", "ServiceChief_person"): "ServiceChiefEmail_text",
    ("EhrmServices", "AssistantManagers_person"): "AssistantManagerEmails_text (semicolon-separated)",
    ("EhrmUserRoles", "User_person"): "Pick the account for each role row (Admin screen or by hand)",
    ("EhrmSbarReports", "SubmittedBy_person"): "SubmittedByName_text (set by the app going forward)",
    ("EhrmWorkflowChanges", "Owner_person"): "OwnerName_text (set by the app going forward)",
}


def write_readme(results, dictionary, version, source: Path, out_dir: Path):
    rel_src = source.relative_to(ROOT).as_posix()
    L = []
    L.append("<!-- Copyright 2026-12-22 Coder, Kyle J. (github.com/KCoderVA) | Licensed under the Apache License, Version 2.0 -->")
    L.append("<!-- GENERATED by src/scripts/python/buildListImportTemplates.py - do not hand-edit; re-run the script. -->")
    L.append("")
    L.append(f"# SharePoint list import templates (v{version})")
    L.append("")
    L.append(f"One Excel file per SharePoint list, built from `{rel_src}` by "
             "[buildListImportTemplates.py](../../scripts/python/buildListImportTemplates.py). "
             "Each file holds exactly one Excel table, so the SharePoint **From Excel** wizard has nothing to choose "
             "between. Cells are real Excel types (Yes/No, dates, numbers, text), so the wizard proposes the right "
             "column type.")
    L.append("")
    L.append("The `.xlsx` files are generated and local-only (git-ignored). Re-run the script to rebuild them:")
    L.append("")
    L.append("```powershell")
    L.append("py -3.14 src\\scripts\\python\\buildListImportTemplates.py")
    L.append("```")
    L.append("")
    L.append("## Files")
    L.append("")
    L.append("| # | List name (use exactly) | File | Table | Columns | Data rows | Sample row to delete |")
    L.append("| --- | --- | --- | --- | --- | --- | --- |")
    for n, r in enumerate(results, 1):
        samp = "Yes (prepended first row)" if r["sample_added"] else "Only rows tagged SAMPLE / `-000` keys"
        L.append(f"| {n} | `{r['name']}` | `{r['file']}` | `{r['table']}` | {len(r['cols'])} | {r['rows']} | {samp} |")
    L.append("")
    L.append("## Import steps (repeat for each list)")
    L.append("")
    L.append("1. On the site, go to **New > List > From Excel** and upload the list's file.")
    L.append("2. Select its only table (`tblXxx`). Name the list exactly as in the table above, without spaces.")
    L.append("3. For each column, check that the wizard's type matches the file's **ImportGuide** sheet. "
             "Change it if not; the type can't be set reliably after import.")
    L.append("4. **Choice columns:** if the wizard offers *Choice*, pick it. Otherwise import as "
             "*Single line of text* and convert it afterwards (**Column settings > Edit > Type: Choice**), "
             "pasting the values from [Choice values](#choice-values).")
    L.append("5. After import, delete the `SAMPLE-DELETE-AFTER-IMPORT` row and any row keyed `SVC-000` / `-P00` / `-000`.")
    L.append("6. Add the list's Person columns by hand ([Person columns to add manually](#person-columns-to-add-manually)).")
    L.append("7. Apply the post-import settings: required, indexed and unique columns, and item-level permissions, "
             "per [the data dictionary](../../../docs/data/).")
    L.append("")
    L.append("> **Internal names.** SharePoint fixes a column's internal name when the column is created. Lists made "
             "with *From Excel* usually get internal names `field_1 ... field_N`; the display names come from the "
             "headers. Power Apps and Power Automate show display names, so formulas still read `ServiceKey_text`. "
             "Expect `field_N` again after re-import. Person columns added by hand get their typed name as the "
             "internal name, so type the exact name below the first time and rename nothing afterwards.")
    L.append("")
    L.append("## Person columns to add manually")
    L.append("")
    L.append("The Excel import can't create *Person or Group* columns, so the templates leave them out. Add each one "
             "after import with **+ Add column > Person**. Type the name exactly, then under **More options** set "
             "**Allow selection of: People only**.")
    L.append("")
    L.append("| List | Column name (type exactly) | Allow multiple selections | Required | Fill from / how | Purpose |")
    L.append("| --- | --- | --- | --- | --- | --- |")
    for r in results:
        for c in r["omitted"]:
            d = dictionary.get((r["name"], c), {})
            multi = "Yes" if "multiple" in str(d.get("SharePoint type", "")).lower() else "No"
            fill = PERSON_FILL_FROM.get((r["name"], c), "Set by the app or flow at run time")
            L.append(f"| `{r['name']}` | `{c}` | {multi} | {d.get('Required') or 'No'} | {fill} | {d.get('Description') or ''} |")
    L.append("")
    L.append("Email text columns (`ServiceChiefEmail_text`, `AssistantManagerEmails_text`, `ReportsToEmail_text`, "
             "`ActorEmail_text`) stay **Single line of text**. They are the keys the app and flows use to resolve people.")
    L.append("")
    L.append("## Choice values")
    L.append("")
    L.append("| List | Column | Values (one per line when pasting into SharePoint) |")
    L.append("| --- | --- | --- |")
    for r in results:
        for c, vals in r["choices"].items():
            L.append(f"| `{r['name']}` | `{c}` | {'; '.join(vals) if vals else '(free values)'} |")
    L.append("")
    L.append("## Column types by list")
    L.append("")
    for r in results:
        L.append(f"### {r['name']}")
        L.append("")
        L.append("| Column | Wizard type |")
        L.append("| --- | --- |")
        for c in r["cols"]:
            L.append(f"| `{c}` | {WIZARD_TYPES[suffix(c)][0]} |")
        L.append("")
    (out_dir / "README.md").write_text("\n".join(L), encoding="utf-8", newline="\n")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--source", type=Path, help="Combined import workbook (default: newest v*_EHRMReadinessTracker_SharePointImport.xlsx)")
    ap.add_argument("--version", help="Version prefix for outputs (default: repo VERSION file)")
    ap.add_argument("--out", type=Path, default=OUT_DIR, help="Output folder")
    args = ap.parse_args(argv)

    source = (args.source or newest_source()).resolve()
    version = args.version or (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    out_dir = args.out.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    wb = load_workbook(source, data_only=True)
    dictionary = read_dictionary(wb)
    results = []
    for name in LIST_ORDER:
        tname, header, data = read_list(wb, name)
        r = build_list(name, tname, header, data, dictionary, version, out_dir)
        results.append(r)
        print(f"{r['file']}: {len(r['cols'])} cols, {r['rows']} rows"
              f"{' (+sample row)' if r['sample_added'] else ''}; omitted {r['omitted'] or 'none'}")
    write_readme(results, dictionary, version, source, out_dir)
    print(f"README: {out_dir / 'README.md'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
