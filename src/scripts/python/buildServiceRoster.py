# Copyright 2026-12-22 Coder, Kyle J. (github.com/KCoderVA)
# Licensed under the Apache License, Version 2.0 (see LICENSE).
"""Clean the Service Line Leadership export into the EhrmServices roster (org hierarchy).

Input  (raw export, never edited): src/sharePoint/v0.1.0_ServiceLineLeadership.xlsx
       columns: Name of Service Line | Title of Primary Manager | Name of Primary Manager | Email
Output (cleaned, generated):       src/sharePoint/v<MODEL_VERSION>_ServiceLineLeadership.xlsx
       sheets: README, Roster, SourceRows, CleanupLog

spModel.service_rows() calls build_units() so the EhrmServices sheet of the import workbook is
seeded from the same roster. buildSharePointWorkbook.py also writes the cleaned workbook.

The curation rules below are keyed by service line and role TITLE only. Names and emails come
from the export at build time; none are hard-coded here.

Run on its own:
    py -3.14 src\\scripts\\python\\buildServiceRoster.py
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo

import spModel as m

ROOT = Path(__file__).resolve().parents[3]
RAW_XLSX = ROOT / "src" / "sharePoint" / "v0.1.0_ServiceLineLeadership.xlsx"
OUT_XLSX = ROOT / "src" / "sharePoint" / f"v{m.MODEL_VERSION}_ServiceLineLeadership.xlsx"

# Role codes for a source row:
#   C    chief of the top-level service line
#   CS   chief of the top-level service line AND owner of section <unit>
#   D    backup / deputy of the top-level chief (no row of their own)
#   DS   owner of section <unit> AND backup of the top-level chief
#   S    owner of section <unit> (level 2) reporting to the top-level chief
#   SR   like S, but the section is a required (critical) reporter
#   SP   section <unit> with no named person; owned by the top-level chief
#   SPR  like SP, but the section is a required (critical) reporter
#   S3   owner of section <unit> (level 3) under the level-2 section <parent>
#   NOTE person is recorded in the top-level row's notes only (e.g. detailed elsewhere)
#   X    omitted: support role, vacant, or duplicate
# Spec: (role, unit, parent, note). A title that repeats in a service uses one spec per occurrence.

ACUTE = "Acute and Inpatient ICU Nursing"
CLC = "CLC, HBPC, BRC & Specialty Nursing"
MHN = "Mental Health Nursing"
OPS = "Nursing Operations"
OUTP = "Outpatient Nursing & CBOCs, CCICM"
SCIN = "SCI Nursing & NODs"
SURGN = "Surgical Nursing"
THER = "Therapy Services"
INFER_NM = "Chief Nurse assignment inferred from the unit name; verify."
INFER_TH = "Reporting line to the Therapy Manager inferred from the title; verify."
SUPPORT = "Support role, not an independent section."


def nm(parent, unit=None, note=INFER_NM):
    return ("S3", unit, parent, note)


SERVICES: dict[str, dict] = {
    "Beneficiary Travel/VTS": {"line": "Administrative", "rules": {"Beneficiary Travel/VTS": [("C",)]}},
    "Chaplain": {"line": "Clinical Support", "rules": {"Chaplain": [("C",)]}},
    "Clinical Documentation Integrity": {"line": "Clinical Support",
                                         "rules": {"RN Advisor & Program Supervisor": [("C",)]}},
    "Clinical Informatics": {"line": "Clinical Support", "rules": {
        "Clinical Applications Coordinator": [
            ("C", None, None, "No chief listed; the first Clinical Applications Coordinator is designated chief. Verify."),
            ("D",)]}},
    "Credentialing and Privileging": {"line": "Administrative", "rules": {
        "C&P Manager": [("C",)], "Health Systems Specialist": [("D",)]}},
    "Dental": {"line": "Clinical", "rules": {
        "Chief": [("NOTE", None, None, "Permanent chief")], "Chief (Acting)": [("C",)],
        "Program Specialist": [("D",)]}},
    "Director's Office": {"line": "Executive Office", "rules": {
        "Business Office Chief": [("C", None, None,
                                   "Only row listed is the Business Office Chief; verify the Director's Office owner.")]}},
    "Education": {"line": "Administrative", "rules": {"Chief": [("C",)]}},
    "Emergency Medicine": {"line": "Clinical", "rules": {"Chief": [("C",)], "Administrative Officer": [("D",)]}},
    "Employee Occupational Health": {"line": "Clinical Support", "rules": {"Chief": [("C",)], "Lead RN": [("D",)]}},
    "Engineering": {"line": "Administrative", "rules": {
        "Chief": [("C",)], "Assistant Chief": [("D",)], "Administrative Officer": [("D",)]}},
    "Environmental Management": {"line": "Administrative", "rules": {"Chief": [("C",)]}},
    "Fiscal": {"line": "Administrative", "rules": {"Finance Officer": [("C",)]}},
    "Geriatrics and Extended Care": {"line": "Clinical", "rules": {"ACOS": [("C",)], "Program Analyst": [("D",)]}},
    "Group Practice Manager (GPM)": {"line": "Administrative", "rules": {
        "Group Practice Manager (GPM)": [("C",)], "Associate GPM": [("D",)]}},
    "HTM/Biomed": {"line": "Clinical Support", "rules": {"Chief": [("C",)], "Assistant Chief": [("D",)]}},
    "Health Promotion": {"line": "Clinical Support", "rules": {"Disease Prevention Program Manager": [("C",)]}},
    "Imaging / Radiology": {"line": "Clinical", "rules": {"Chief": [("C",)], "Administrative Officer": [("D",)]}},
    "Medicine Service Line": {"line": "Clinical", "rules": {
        "Chief of Medicine": [("C",)], "Business Manager": [("D",)],
        "Associate Chief Medicine - Inpatient": [("DS", "Inpatient Medicine")],
        "Associate Chief Medicine - Spec": [("DS", "Medicine Specialties")],
        "Lead Program Support Assistant": [("X", None, None, SUPPORT)]}},
    "Primary Care Service Line": {"line": "Clinical", "rules": {
        "Chief": [("C",)], "General Medicine": [("DS", "General Medicine")]}},
    "Mental Health Service Line (MHSL)": {"line": "Clinical", "rules": {
        "Chief": [("C",)], "Assistant Chief of MHSL": [("D",)], "Business Manager": [("D",)],
        "Administrative Officer": [("D",)],
        "Associate Chief of Inpatient MH": [("DS", "Inpatient Mental Health")],
        "Associate Chief of Outpatient MH": [("DS", "Outpatient Mental Health")],
        "Chief of Psychiatry": [("S", "Psychiatry")], "Chief Psychology": [("S", "Psychology")],
        "Secretary": [("X", None, None, SUPPORT)]}},
    "Neurology": {"line": "Clinical", "rules": {"Acting Chief": [("C",)], "Administrative Officer": [("D",)]}},
    "Nuclear Medicine": {"line": "Clinical", "rules": {
        "Chief": [("C",)], "Administrative Assistant": [("D", None, None, "Only listed backup.")]}},
    "Nursing Services": {"line": "Clinical", "required": False,
                         "note": "Facility executive roll-up (ADPCS). The nine Chief Nurse / Sterile Processing sections are the required reporters.",
                         "rules": {
        "Associate Director Patient Care Services (ADPCS)": [("C",)],
        "ADPCS HSS": [("D",)], "Deputy Associate Director PCS": [("D",)],
        "ADPCS Executive Assistant": [("X", None, None, SUPPORT)],
        "Chief of Sterile Processing Svc": [("SR", "Sterile Processing Service")],
        "Chief Nurse Acute and Inpatient ICU": [("SR", ACUTE)],
        "Chief Nurse CLC, HBPC, BRC & Specialty Services": [("SR", CLC)],
        "Chief Nurse Mental Health": [("SR", MHN)],
        "Chief Nurse Operations": [("SR", OPS)],
        "Chief Nurse Outpatient Nursing & CBOCs, CCICM": [("SR", OUTP)],
        "Chief Nurse, Nursing Excellence": [("SPR", "Nursing Excellence", None,
                                             "Source note: Nursing Excellence positions report directly to the ADPCS, so the ADPCS owns this section. Verify who attests.")],
        "Chief Nurse SCI, NODs": [("SR", SCIN)],
        "Chief Nurse, Surgery": [("SR", SURGN)],
        "CCICM": [("S3", "CCICM", OUTP,
                   "Source cell listed the Outpatient Chief Nurse first (already the parent); the next person is designated owner. Verify.")],
        "Primary Care Nurse Manager": [nm(OUTP, "Primary Care Nursing")],
        "Ambulatory Care PSA": [("X", None, None, SUPPORT)],
        "NM CBOC Aurora": [nm(OUTP)], "NM CBOC Hoffman Estates": [nm(OUTP)], "NM CBOC Joliet": [nm(OUTP)],
        "NM CBOC Kankakee": [nm(OUTP)], "NM CBOC LaSalle": [nm(OUTP)], "NM CBOC Oak Lawn": [nm(OUTP)],
        "NM Renal Dialysis Unit": [nm(CLC)],
        "NM Resource Pool and Patient Flow": [nm(OPS)],
        "NM Emergency Department": [nm(OPS)],
        "NM CMICU, 10W OBS, RRT, CCL": [nm(ACUTE)], "NM SICU, PICC": [nm(ACUTE)],
        "NM 9E/9W Hem/One Tele, RT": [nm(ACUTE, "9E/9W Hem/Onc Tele, RT")],
        "NM 8E/8W Cardiology Central": [nm(ACUTE)], "NM 7E Med/Surgical Telemetry": [nm(ACUTE)],
        "NM 7W Stepdown, PCCs (Acting NM)": [nm(ACUTE)],
        "NM CLC-1C Skilled Care": [nm(CLC)], "NM CLC-1B Sub-Acute Rehab, Geriatric Clinic": [nm(CLC)],
        "NM CLC-2C Skilled Care, CLC-2B Hospice": [nm(CLC)],
        "NM CLC MDS Restorative Care - Admissions": [nm(CLC)],
        "NM Acute Rehab 11E/11W and BRC": [nm(CLC)], "NM HBPC, SCI, OH": [nm(CLC)],
        "NM GI Lab, Bronchoscopy, Special Procedures": [nm(CLC)],
        "NM Medical Subspecialties, COVID Program Planner": [nm(CLC)],
        "NM GMC (PACT 10E, 228), Women's Health Clinic": [nm(OUTP)],
        "NM PACT 3rd Floor, Saturday PACT clinic, Resident PACT C, Primary Care PACT": [nm(OUTP)],
        "NM CCHT": [nm(OUTP)], "NM GMC (PACT C), EOH, CVC (Acting)": [nm(OUTP)],
        "NM RCF": [nm(MHN)],
        "NM SCI-N": [nm(SCIN)], "NM SCI-S, SCI Outpatient, SCI HBPC": [nm(SCIN)],
        "NM GU, ASU, IR (Acting)": [nm(SURGN)], "NM OR, PACU": [nm(SURGN)], "NM Surgical Clinics/ENT": [nm(SURGN)],
        "NM 2S": [nm(MHN)], "NM 2N SARRTP, Outpatient Mental Health": [nm(MHN)],
        "Wound Care": [nm(CLC, "Wound Care",
                          INFER_NM + " Source cell listed four people; the first is designated owner.")],
    }},
    "Nutrition and Food Services": {"line": "Clinical Support", "rules": {
        "Chief": [("NOTE", None, None, "Permanent chief")],
        "Clinical Section Chief": [("DS", "Clinical Nutrition")],
        "Food Service Section Chief / Acting Chief": [("CS", "Food Service")],
        "Administrative Officer": [("D",)]}},
    "Pathology & Lab Med (VISN 12)": {"line": "Clinical Support", "rules": {
        "Chief": [("C",)], "Administrative Director/Laboratory Manager": [("D",)],
        "General Diagnostics Lab Manager": [("DS", "General Diagnostics Laboratory")]}},
    "Patient Administration": {"line": "Administrative", "rules": {
        "Chief": [("C",)], "EHRM Program Specialist": [("D",)], "Administrative Officer": [("D",)],
        "Supervisory Medical Support Assistant; Specialty Section Chief": [("S", "Specialty Section")],
        "Supervisory Advanced Medical Support Assistant": [("S", "Advanced Medical Support Assistants")],
        "HIMS": [("S", "HIMS")], "PAS Supervisor; CBOC Section Chief": [("S", "CBOC Section")],
        "Inpatient Section Chief": [("S", "Inpatient Section")],
        "Ambulatory Section Chief": [("S", "Ambulatory Section")],
        "Administrator on Duty (AOD)": [("S", "Administrator on Duty (AOD)")],
        "Eligibility": [("S", "Eligibility")]}},
    "Pharmacy": {"line": "Clinical", "rules": {
        "Chief": [("C",)], "Supervisors": [("D",)], "Administrative Officer": [("D",)],
        "Associate Chief of Acute Care Clinical": [("S", "Acute Care Clinical Pharmacy")],
        "Associate Chief of Ambulatory Care": [("S", "Ambulatory Care Pharmacy")]}},
    "Prosthetic and Sensory Aids Service": {"line": "Clinical Support", "rules": {
        "Chief (Acting)": [("C",)], "Lab Chief": [("DS", "Prosthetics Lab")]}},
    "Quality & Patient Safety": {"line": "Administrative", "rules": {
        "Chief": [("C",)], "Deputy Chief": [("D",)], "HSS to Chief of QPS": [("D",)],
        "Risk Manager": [("S", "Risk Management")], "Infection Control Manager": [("S", "Infection Control")],
        "Utilization Manager": [("S", "Utilization Management")],
        "Quality Performance Improvement": [("S", "Quality Performance Improvement")]}},
    "Radiation Oncology": {"line": "Clinical", "rules": {
        "Chief": [("C",)], "Administrative Officer": [("D",)],
        "Therapeutic Medical Physicist Chief": [("S", "Medical Physics")],
        "Radiation Therapist Supervisor": [("S", "Radiation Therapy")]}},
    "Rehabilitation (PM&R)": {"line": "Clinical", "rules": {
        "Chief": [("C",)],
        "Assistant Chief of PM&R, Outpatient": [("DS", "Outpatient PM&R")],
        "Assistant Chief of PM&R, Inpatient / TBI and Cardiac Rehab Area": [("DS", "Inpatient PM&R, TBI and Cardiac Rehab")],
        "Audiology & Speech Pathology": [("S", "Audiology & Speech Pathology")],
        "Chief, Central Blind Rehabilitation Center": [("S", "Central Blind Rehabilitation Center")],
        "Therapy Manager": [("S", THER)],
        "Physical Therapy Supervisor": [("S3", "Physical Therapy", THER, INFER_TH)],
        "Occupational Therapy Supervisor": [("S3", "Occupational Therapy", THER, INFER_TH)],
        "Kineseotherapy Supervisor": [("S3", "Kinesiotherapy", THER, INFER_TH)],
        "CBOC Therapy Supervisor": [("S3", "CBOC Therapy", THER, INFER_TH)],
        "Recreational and Creative Arts Therapist Supervisor": [("S3", "Recreation and Creative Arts Therapy", THER, INFER_TH)],
        "Associate Chief of Rehab - Prosthetics and Sensory Aides": [("S", "Rehab Prosthetics and Sensory Aids")],
        "Program Support Assistant": [("X", None, None, SUPPORT)]}},
    "Research": {"line": "Other", "rules": {"ACOS": [("C",)], "Administrative Officer": [("D",)]}},
    "Social Work Service": {"line": "Clinical", "rules": {
        "Chief": [("C",)], "Administrative Officer": [("D",)],
        **{t: [("S", t.removeprefix("Manager, ").removesuffix(" (Acting)"))] for t in [
            "Manager, Inpatient Medicine/Surgery/Amb Care", "Manager, Post-9/11 Military 2 VA (M2VA)",
            "Manager, PACT & Intern Coordinator (Acting)", "Manager, Mental Health/Suicide Prevention",
            "Manager, MHICM/MHICM Range", "Manager, Addiction Treatment Program", "Manager, SARRTP",
            "Manager, HUD-VASH", "Manager, HCHV", "Manager, Geriatrics", "Manager, HHA/CADHC, Home Respite",
            "Manager, Mental Health Clinic", "Manager, Caregiver Support Program"]}}},
    "Spinal Cord Injury & Disorders": {"line": "Clinical", "rules": {
        "Chief": [("C",)], "SCI Coordinator": [("D",)], "Administrative Officer": [("D",)],
        "Secretary": [("X", None, None, SUPPORT)]}},
    "Supply Chain Management": {"line": "Administrative", "rules": {
        "Chief (Acting)": [("C",)], "Administrative Officer": [("D",)],
        "Chief, Central Supply": [("S", "Central Supply")],
        "Chief Expendable Supply Distribution": [("S", "Expendable Supply Distribution")]}},
    "Surgical Service Line": {"line": "Clinical", "rules": {
        "Service Line Manager": [("C",)], "Associate Chief": [("X", None, None, "Vacant.")],
        "Administrative Officer": [("D",)], "Secretary": [("X", None, None, "Vacant.")],
        "Anesthesia Chief": [("S", "Anesthesia")]}},
    "VA Center for Development & Civic Engagement": {"line": "Administrative", "rules": {
        "Chief": [("C",)], "Service Specialist": [("D",)], "Secretary": [("X", None, None, "Vacant.")]}},
    "Whole Health and Employee Engagement": {"line": "Administrative", "rules": {
        "Chief": [("C",)], "Program Specialist": [("D",)], "Employee Whole Health Coordinator": [("D",)],
        "Program Support Assistant": [("X", None, None, SUPPORT)]}},
    "Women's Health": {"line": "Clinical", "rules": {
        "Program Manager": [("C",)], "Program Support Assistant": [("D", None, None, "Only listed backup.")]}},
}

ACTING = re.compile(r"\s*\(Acting( NM)?\)|^Acting\s+", re.I)
CRED = re.compile(r"^(MD|DO|DDS|PhD|Ph\.D\.|PharmD|RN|LCSW|MHA|MSc|BS|MS|CTRS|Jr\.?)$", re.I)
UNIT_TITLE_FIXES = {"Kineseotherapy Supervisor": "Kinesiotherapy Supervisor",
                    "Associate Chief Medicine - Spec": "Associate Chief Medicine - Specialty",
                    "NM 9E/9W Hem/One Tele, RT": "NM 9E/9W Hem/Onc Tele, RT",
                    "Associate Chief of Rehab - Prosthetics and Sensory Aides":
                        "Associate Chief of Rehab - Prosthetics and Sensory Aids"}


def clean(s) -> str:
    return re.sub(r"\s+", " ", str(s or "").replace("\ufffd", "-").replace("\u2013", "-")).strip()


@dataclass
class Person:
    name: str
    email: str
    acting: bool = False
    notes: list[str] = field(default_factory=list)


@dataclass
class Unit:
    service: str
    name: str  # unit name (top-level = service name)
    level: int
    line: str
    chief: Person | None = None
    chief_title: str = ""
    parent: "Unit | None" = None
    required: bool = False
    assistants: list[Person] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)
    review: bool = False
    key: str = ""
    sort: int = 0
    children: list["Unit"] = field(default_factory=list)

    @property
    def title(self) -> str:
        top = self
        while top.parent:
            top = top.parent
        return self.name if self.level == 1 else f"{top.name} - {self.name}"

    def add_assistant(self, p: Person):
        known = {a.email.lower() for a in self.assistants}
        if self.chief:
            known.add(self.chief.email.lower())
        if p.email and p.email.lower() not in known:
            self.assistants.append(p)

    def to_sp_row(self) -> dict:
        top = self
        while top.parent:
            top = top.parent
        return {
            "Title": self.title,
            "ServiceKey_text": self.key,
            "ServiceChiefName_text": self.chief.name if self.chief else None,
            "ServiceChiefTitle_text": self.chief_title or None,
            "ServiceChiefEmail_text": self.chief.email if self.chief else None,
            "ChiefIsActing_bool": bool(self.chief and self.chief.acting),
            "AssistantManagerNames_text": "; ".join(a.name for a in self.assistants) or None,
            "AssistantManagerEmails_text": "; ".join(a.email for a in self.assistants) or None,
            "ServiceLine_choice": self.line,
            "OrgLevel_num": self.level,
            "ParentServiceKey_text": self.parent.key if self.parent else None,
            "ReportsToEmail_text": self.parent.chief.email if self.parent and self.parent.chief else None,
            "ParentDepartment_text": top.name,
            "ReportingRequired_bool": self.required,
            "IsActive_bool": True,
            "SortOrder_num": self.sort,
            "NeedsReview_bool": self.review,
            "Notes_mtext": " ".join(self.notes) or None,
        }


def parse_people(name_cell, email_cell, log, rownum) -> list[Person]:
    names_raw = clean(name_cell)
    emails = [e.strip() for e in clean(email_cell).split(";") if e.strip()]
    if not emails or "@" not in emails[0]:
        return []
    if ";" in names_raw:
        names = [n.strip() for n in names_raw.split(";") if n.strip()]
    elif len(emails) > 1:
        names = [n.strip() for n in names_raw.split(",") if n.strip()]
    else:
        names = [names_raw]
    people = []
    for i, n in enumerate(names):
        p = Person("", "")
        m_det = re.search(r"\s+-\s+currently detailed (.+)$", n, re.I)
        if m_det:
            p.notes.append(f"Currently detailed {m_det.group(1).strip()}.")
            n = n[:m_det.start()]
        n = re.sub(r"^Dr\.\s+", "", n)
        for paren in re.findall(r"\(([^)]*)\)\s*$", n):
            n = n[:n.rfind("(")].strip()
            if paren.lower() == "acting":
                p.acting = True
            elif paren.lower().startswith("acting"):
                p.acting = True
            elif paren in ("NM", "Asst. NM"):
                pass
            else:
                p.notes.append(f"Also known as {paren}.")
        if "(acting)" in n.lower():
            p.acting = True
            n = re.sub(r"\s*\(acting\)", "", n, flags=re.I)
        p.name = n.strip().rstrip(",")
        if i < len(emails):
            p.email = emails[i]
            people.append(p)
        else:
            log.append((rownum, f"Name '{p.name}' has no email in the cell", "Kept in notes only"))
            extra = re.findall(r"Also known as (.+)\.$", " ".join(p.notes))
            people[0].notes.append(f"Also listed: {p.name}" + (f" ({extra[0]})." if extra else "."))
    for p in people:
        check_name(p, log, rownum)
    return people


def _name_tokens(name: str) -> list[str]:
    base = name.split(",")[0]
    return [t for t in re.split(r"[\s.]+", base) if t and not CRED.match(t) and len(t) > 1]


def check_name(p: Person, log, rownum):
    local = re.sub(r"\d.*$", "", p.email.split("@")[0]).lower()
    parts = [x for x in local.split(".") if x]
    toks = [t.lower().replace("'", "") for t in _name_tokens(p.name)]
    if len(parts) < 2 or len(toks) < 2:
        return
    first, last = parts[0], parts[-1]
    if toks[0] == last and toks[-1] == first:
        fixed = f"{p.name.split()[-1]} {' '.join(p.name.split()[:-1])}"
        log.append((rownum, f"Name '{p.name}' was in Last First order (email {p.email})", f"Reordered to '{fixed}'"))
        p.name = fixed
        return
    flat = [t.replace("-", "") for t in toks]
    last_ok = last.replace("-", "") in set(flat[1:]) | {"".join(flat[1:]), "".join(flat[-2:])}
    if not last_ok:
        log.append((rownum, f"Surname in name '{p.name}' differs from email {p.email}", "Kept as listed; verify spelling"))
    elif toks[0] != first and not first.startswith(toks[0]) and not toks[0].startswith(first):
        log.append((rownum, f"First name in '{p.name}' differs from email {p.email} (nickname or spelling?)",
                    "Kept as listed; verify"))


def build_units(collect=None):
    wb = load_workbook(RAW_XLSX, read_only=True)
    ws = wb.worksheets[0]
    log, src = [], []
    used: dict[tuple, int] = {}
    tops: dict[str, Unit] = {}
    pending = []  # (rownum, service, spec, title, people)
    for rownum, row in enumerate(ws.iter_rows(min_row=2, values_only=True), 2):
        if not any(row):
            continue
        svc_raw, title_raw, name_raw, email_raw = (list(row) + [None] * 4)[:4]
        svc, title = clean(svc_raw), clean(title_raw)
        if svc != str(svc_raw) or title != str(title_raw):
            log.append((rownum, "Whitespace or encoding artifact in service/title", f"Cleaned to '{svc}' / '{title}'"))
        cfg = SERVICES.get(svc)
        if cfg is None:
            raise SystemExit(f"Row {rownum}: no rule for service '{svc}'. Add it to SERVICES.")
        specs = cfg["rules"].get(title)
        if specs is None:
            raise SystemExit(f"Row {rownum}: no rule for '{svc}' / '{title}'. Add it to SERVICES.")
        i = used.get((svc, title), 0)
        used[(svc, title)] = i + 1
        spec = (tuple(specs[min(i, len(specs) - 1)]) + (None, None, None))[:4]
        people = parse_people(name_raw, email_raw, log, rownum)
        if not people and spec[0] not in ("X", "SP", "SPR"):
            log.append((rownum, f"No usable person for '{svc}' / '{title}' ({clean(name_raw)})", "Omitted"))
            spec = ("X", None, None, f"No person: {clean(name_raw)}")
        if svc not in tops:
            tops[svc] = Unit(svc, svc, 1, cfg["line"], required=cfg.get("required", True))
            if cfg.get("note"):
                tops[svc].notes.append(cfg["note"])
        pending.append((rownum, svc, spec, title, people, clean(name_raw), clean(email_raw)))

    sections: dict[tuple, Unit] = {}

    def disp(rownum, svc, title, name, email, what, unit=None, note=None):
        src.append({"row": rownum, "service": svc, "title": title, "name": name, "email": email,
                    "disposition": what, "unit": unit, "note": note})

    # Pass 1: chiefs, so backups and sections can attach to them.
    for rownum, svc, (role, unit, parent, note), title, people, name, email in pending:
        top = tops[svc]
        if role in ("C", "CS"):
            if top.chief:
                raise SystemExit(f"Row {rownum}: second chief for {svc}")
            p = people[0]
            acting = p.acting or role == "CS" or bool(ACTING.search(title))
            top.chief = Person(p.name, p.email, acting, list(p.notes))
            top.chief_title = "Chief" if role == "CS" else ACTING.sub("", title).strip() or title
            if role == "CS":
                top.notes.append(f"Acting chief also leads the {unit} section.")
            top.notes += people[0].notes
            if note:
                top.notes.append(note)
                top.review = True
            for extra in people[1:]:
                top.add_assistant(extra)
    # Pass 2: sections (level 2), then level 3.
    for lvl_roles in (("CS", "DS", "S", "SR", "SP", "SPR"), ("S3",)):
        for rownum, svc, (role, unit, parent, note), title, people, name, email in pending:
            if role not in lvl_roles:
                continue
            top = tops[svc]
            par = top if role != "S3" else sections[(svc, parent)]
            if unit is None:
                unit = re.sub(r"\s*\(Acting( NM)?\)$", "", re.sub(r"^NM\s+", "", title))
            u = Unit(svc, unit, par.level + 1, top.line, parent=par, required=(role in ("SR", "SPR")))
            if role in ("SP", "SPR"):
                u.chief, u.chief_title = top.chief, top.chief_title
            else:
                u.chief = people[1] if unit == "CCICM" and len(people) > 1 else people[0]
                rest = [p for p in people if p is not u.chief and p.email.lower() != par.chief.email.lower()]
                u.chief_title = UNIT_TITLE_FIXES.get(title, title)
                if u.chief_title != title:
                    log.append((rownum, f"Title typo '{title}'", f"Corrected to '{u.chief_title}'"))
                for p in rest:
                    u.add_assistant(p)
                if ACTING.search(title):
                    u.chief.acting = True
                u.notes += u.chief.notes
            if role == "CS":
                u.chief_title = title.split(" / ")[0]
            if note:
                u.notes.append(note)
            if note and ("verify" in note.lower() or "inferred" in note.lower()):
                u.review = True
            if (svc, unit) in sections:
                raise SystemExit(f"Row {rownum}: duplicate section {svc}/{unit}")
            sections[(svc, unit)] = u
            par.children.append(u)
            if role == "DS":
                top.add_assistant(u.chief)
            what = {"CS": "Chief + section owner", "DS": "Section owner + backup of chief",
                    "S": "Section owner", "SR": "Section owner (required reporter)",
                    "SP": "Section (owned by chief)", "SPR": "Section owned by chief (required reporter)", "S3": "Sub-section owner"}[role]
            disp(rownum, svc, title, name, email, what, u.title, note)
    # Pass 3: backups, notes and omissions.
    for rownum, svc, (role, unit, parent, note), title, people, name, email in pending:
        top = tops[svc]
        if role == "C":
            disp(rownum, svc, title, name, email, "Chief", top.title, note)
        elif role == "D":
            before = len(top.assistants)
            for p in people:
                top.add_assistant(p)
            what = "Backup of chief" if len(top.assistants) > before else "Duplicate person (already listed)"
            if what.startswith("Duplicate"):
                log.append((rownum, f"{name} listed again as '{title}'", "Merged; one entry kept"))
            disp(rownum, svc, title, name, email, what, top.title, note)
        elif role == "NOTE":
            p = people[0]
            top.notes.append(f"{note}: {p.name} ({p.email}). {' '.join(p.notes)}".strip())
            top.review = True
            disp(rownum, svc, title, name, email, "Recorded in notes", top.title, note)
        elif role == "X":
            disp(rownum, svc, title, name, email, "Omitted", None, note)
    for top in tops.values():
        if not top.chief:
            raise SystemExit(f"{top.service}: no chief")
        if top.chief.acting:
            top.notes.insert(0, "Chief is acting.")

    # Keys: top level alphabetical, children in source order.
    ordered = sorted(tops.values(), key=lambda u: u.name.lower())
    out, n = [], 0

    def walk(u, key):
        nonlocal n
        n += 1
        u.key, u.sort = key, n * 10
        out.append(u)
        for j, c in enumerate(u.children, 1):
            walk(c, f"{key}-{j:02d}")

    for i, top in enumerate(ordered, 1):
        walk(top, f"SVC-{i:03d}")
    if collect is not None:
        collect["log"], collect["src"] = log, sorted(src, key=lambda r: r["row"])
    return out


HDR_FILL = PatternFill("solid", fgColor="1F3864")
HDR_FONT = Font(bold=True, color="FFFFFF")


def _sheet(wb, title, header, rows, widths, table=None):
    ws = wb.create_sheet(title)
    ws.append(header)
    for r in rows:
        ws.append(r)
    for c in ws[1]:
        c.fill, c.font = HDR_FILL, HDR_FONT
    ws.freeze_panes = "B2"
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")
    if table:
        t = Table(displayName=table, ref=f"A1:{get_column_letter(len(header))}{max(len(rows), 1) + 1}")
        t.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
        ws.add_table(t)
    return ws


def write_workbook() -> Path:
    if OUT_XLSX == RAW_XLSX:
        raise SystemExit("Output would overwrite the raw export; bump MODEL_VERSION.")
    info: dict = {}
    units = build_units(info)
    wb = Workbook()
    wb.remove(wb.active)
    req = sum(u.required for u in units)
    _sheet(wb, "README", ["Topic", "Detail"], [
        ["Purpose", "Cleaned Service Line Leadership roster with the supervisory hierarchy. It seeds the EhrmServices sheet of the SharePoint import workbook."],
        ["Source", f"{RAW_XLSX.name} (raw export from another project, kept unmodified)."],
        ["Generated", f"v{m.MODEL_VERSION} by src/scripts/python/buildServiceRoster.py. Do not hand-edit; change the rules in the script or the source export and rebuild."],
        ["Counts", f"{len(units)} rows: {sum(u.level == 1 for u in units)} top-level service lines, {sum(u.level == 2 for u in units)} level-2 sections, {sum(u.level == 3 for u in units)} level-3 sub-sections. {req} required reporters."],
        ["Hierarchy", "Every service line has one chief. Deputies, administrative officers and similar backups are listed as assistants of the chief. Section owners have their own row with ParentServiceKey_text and ReportsToEmail_text pointing to their supervisor. Associate chiefs that lead a section are both: section owner and assistant of the chief."],
        ["Nursing", "Nursing Services (ADPCS) is the executive roll-up. The eight Chief Nurse sections plus Sterile Processing are required reporters; Nurse Managers are level-3 rows under their Chief Nurse and are not required reporters. The Chief Nurse for each Nurse Manager was inferred from the unit name and is flagged NeedsReview."],
        ["Review", "Rows with NeedsReview = TRUE contain an inference or a source ambiguity. See CleanupLog and SourceRows."],
        ["Keys", "SVC-### = service line (alphabetical), -## = section, -##-## = sub-section. Once imported, keys are permanent: add new units with new keys rather than renumbering."],
    ], [14, 130])
    cols = ["Title", "ServiceKey_text", "ServiceChiefName_text", "ServiceChiefTitle_text", "ServiceChiefEmail_text",
            "ChiefIsActing_bool", "AssistantManagerNames_text", "AssistantManagerEmails_text", "ServiceLine_choice",
            "OrgLevel_num", "ParentServiceKey_text", "ReportsToEmail_text", "ParentDepartment_text",
            "ReportingRequired_bool", "IsActive_bool", "SortOrder_num", "NeedsReview_bool", "Notes_mtext"]
    rows = [[u.to_sp_row()[c] for c in cols] for u in units]
    _sheet(wb, "Roster", cols, rows, [44, 14, 28, 34, 34, 10, 40, 50, 16, 8, 14, 30, 30, 10, 8, 8, 10, 70], "tblServiceRoster")
    src = info["src"]
    _sheet(wb, "SourceRows", ["Source row", "Service line", "Title", "Name (as listed)", "Email (as listed)",
                              "Disposition", "Roster row", "Rule note"],
           [[r["row"], r["service"], r["title"], r["name"], r["email"], r["disposition"], r["unit"], r["note"]]
            for r in src], [10, 30, 40, 34, 40, 28, 44, 60], "tblSourceRows")
    _sheet(wb, "CleanupLog", ["Source row", "Issue", "Action"], sorted(info["log"]), [10, 80, 60], "tblCleanupLog")
    wb.save(OUT_XLSX)
    print(f"OK: {len(units)} roster rows ({req} required), {len(src)} source rows, {len(info['log'])} log entries")
    print(OUT_XLSX)
    return OUT_XLSX


if __name__ == "__main__":
    write_workbook()
