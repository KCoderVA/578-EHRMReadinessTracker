# Copyright 2026-12-22 Coder, Kyle J. (github.com/KCoderVA)
# Licensed under the Apache License, Version 2.0 (see LICENSE).
"""Single source of truth for the 578 EHRM Readiness Tracker SharePoint data model.

buildSharePointWorkbook.py reads this module to generate the import workbook,
the schema JSON and the data dictionary. Change the model HERE, then rebuild.

Column naming (Auto-Competencies D-019): PascalCaseName_typeSuffix, <= 32 characters.
Suffixes: text, mtext, num, bool, date, dt, choice, person, url.
Title is the SharePoint built-in column and is the readable key of every list.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, timedelta

SAMPLE_TAG = "SAMPLE-DELETE-AFTER-IMPORT"
MODEL_VERSION = "0.1.1"

# suffix -> (SharePoint column type, Excel import wizard type, Excel number format)
TYPES = {
    "text": ("Single line of text", "Single line of text", None),
    "mtext": ("Multiple lines of text", "Multiple lines of text", None),
    "num": ("Number", "Number", "General"),
    "bool": ("Yes/No", "Yes/No", None),
    "date": ("Date only", "Date and time", "yyyy-mm-dd"),
    "dt": ("Date and time", "Date and time", "yyyy-mm-dd hh:mm"),
    "choice": ("Choice", "Single line of text (convert to Choice after import)", None),
    "person": ("Person or Group", "Person or Group", None),
    "url": ("Hyperlink", "Hyperlink", None),
}

CHOICES = {
    "ResponseValue": ["Yes", "In Progress", "No", "N/A"],
    "Rating": ["Ready", "Mitigation Required", "Critical Risk"],
    "SubmissionStatus": ["Not Started", "Draft", "Submitted", "Returned", "Late", "Missed"],
    "OverallRag": ["Not Rated", "Green", "Yellow", "Red"],
    "ReviewStatus": ["Not Reviewed", "Reviewed", "Follow-up Needed"],
    "PeriodStatus": ["Scheduled", "Open", "Closed", "Locked"],
    "Trend": ["First Report", "Improving", "Unchanged", "Worsening", "Not Applicable"],
    "ValueKind": ["None", "Count", "Percent", "Text"],
    "SbarTrigger": ["No", "On Response No", "On Critical Risk"],
    "SbarStatus": ["Submitted", "Acknowledged", "In Review", "Mitigating", "Resolved", "Closed"],
    "Severity": ["Moderate", "High", "Showstopper"],
    "TriggerSource": ["Checklist Item", "Workflow Critical Risk", "Manual"],
    "WorkflowStatus": ["Not Started", "Planning", "In Progress", "Ready", "Cancelled"],
    "WorkflowArea": ["Scheduling", "Clinical Documentation", "Orders and Results", "Pharmacy",
                     "Referrals and Consults", "Pools and Worklists", "Patient Communication",
                     "Staffing and Roles", "Other"],
    "UserRole": ["Service Chief", "Assistant Manager", "Executive Leadership", "Executive Support",
                 "Super User", "App Owner"],
    "ServiceLine": ["Clinical", "Clinical Support", "Administrative", "Executive Office", "Other"],
    "EventType": ["App Open", "Draft Saved", "Submitted", "Attested", "SBAR Submitted",
                  "Reviewed", "Record Edited", "Reminder Sent", "Escalation Sent", "Error", "Other"],
    "EventSource": ["Canvas App", "Power Automate", "Manual Admin", "Script"],
    "ConfigGroup": ["General", "Attestation", "Help Text", "Notifications", "Thresholds"],
    "ConfigValueType": ["Text", "Number", "Date", "Boolean"],
}


@dataclass
class Col:
    name: str
    required: bool = False
    desc: str = ""
    choices: str | None = None  # key in CHOICES
    default: str | None = None
    indexed: bool = False
    multi: bool = False  # person/choice multi-select
    action: str = ""  # post-import action

    @property
    def suffix(self) -> str:
        return self.name.rsplit("_", 1)[1] if "_" in self.name else "text"


@dataclass
class SpList:
    name: str
    title_meaning: str
    purpose: str
    volume: str
    permissions: str
    cols: list[Col]
    rows: list[dict] = field(default_factory=list)  # seeded real rows
    sample: dict = field(default_factory=dict)  # sample row overrides

    @property
    def table(self) -> str:
        return "tbl" + self.name.replace("Ehrm", "")


def C(name, req=False, desc="", ch=None, default=None, idx=False, multi=False, action=""):
    return Col(name, req, desc, ch, default, idx, multi, action)


LISTS: list[SpList] = []

LISTS.append(SpList(
    "EhrmServices", "Service name (top level) or 'Service - Section' (sub-units)",
    "Org roster: every service line, its sections and sub-sections, each with one accountable chief, backups and the supervisor it reports to. Drives the Service drop-down and the 'who has not attested' dashboard. Seeded from the cleaned Service Line Leadership roster (buildServiceRoster.py).",
    "~45 service lines + ~100 sections", "Read: all app users. Edit: App Owner only.",
    [
        C("ServiceKey_text", True, "Stable key used by every other list: SVC-### (service line), SVC-###-## (section), SVC-###-##-## (sub-section).", idx=True, action="Enforce unique values"),
        C("ServiceChiefName_text", False, "Display name of the current chief / manager of this unit (denormalized for fast display)."),
        C("ServiceChiefTitle_text", False, "Position title of the chief as listed in the leadership roster."),
        C("ServiceChiefEmail_text", False, "Chief's work email. Used to match User().Email and to fill ServiceChief_person.", idx=True),
        C("ChiefIsActing_bool", False, "TRUE when the chief is serving in an acting capacity.", default="FALSE"),
        C("ServiceChief_person", False, "Chief account. Leave blank in the import; fill after import from ServiceChiefEmail_text.", action="Set Person column to people only"),
        C("AssistantManagerNames_text", False, "Backups / deputies who may submit on the chief's behalf (semicolon-separated)."),
        C("AssistantManagerEmails_text", False, "Emails of the backups, same order as AssistantManagerNames_text."),
        C("AssistantManagers_person", False, "Backup accounts. Fill after import from AssistantManagerEmails_text.", multi=True, action="Allow multiple selections"),
        C("ServiceLine_choice", False, "Grouping used for roll-up reporting.", "ServiceLine"),
        C("OrgLevel_num", False, "1 = service line, 2 = section, 3 = sub-section."),
        C("ParentServiceKey_text", False, "ServiceKey_text of the unit this one reports to (blank for service lines).", idx=True),
        C("ReportsToEmail_text", False, "Email of the parent unit's chief (the supervisor of this unit's chief)."),
        C("ParentDepartment_text", False, "Name of the top-level service line this unit belongs to."),
        C("ExecutiveSponsor_text", False, "Executive Leadership member the service rolls up to (role or name)."),
        C("ReportingRequired_bool", True, "TRUE = required (critical) reporter tracked for non-attestation. FALSE = listed for hierarchy and routing only.", default="TRUE"),
        C("IsActive_bool", True, "Soft delete. Never remove rows that have history.", default="TRUE", idx=True),
        C("SortOrder_num", False, "Display order in drop-downs (hierarchy order)."),
        C("NeedsReview_bool", False, "TRUE when the roster row contains an inference or source ambiguity to confirm.", default="FALSE"),
        C("Notes_mtext", False, "Admin notes (acting status, details, inferences)."),
    ],
    sample={"Title": "Sample Service (delete after import)", "ServiceKey_text": "SVC-000",
            "ServiceChiefName_text": SAMPLE_TAG, "ServiceLine_choice": "Clinical",
            "ReportingRequired_bool": True, "IsActive_bool": True, "SortOrder_num": 0},
))

LISTS.append(SpList(
    "EhrmUserRoles", "User display name",
    "Maps users to app roles and services so the app and flows can route access, reminders and escalations without hard-coding names.",
    "~150 rows", "Read: all app users. Edit: App Owner only.",
    [
        C("User_person", True, "The user's account. Fill after import.", action="Set Person column to people only"),
        C("UserRole_choice", True, "Role in the app.", "UserRole", idx=True),
        C("ServiceKey_text", False, "Service the user belongs to (blank for executives).", idx=True),
        C("ReceivesAlerts_bool", False, "Receives reminder / escalation / SBAR emails.", default="TRUE"),
        C("IsActive_bool", True, "Soft delete.", default="TRUE", idx=True),
        C("Notes_mtext", False, "Admin notes."),
    ],
    sample={"Title": "Sample User (delete after import)", "UserRole_choice": "Service Chief",
            "ServiceKey_text": "SVC-000", "ReceivesAlerts_bool": True, "IsActive_bool": True},
))

LISTS.append(SpList(
    "EhrmReportingPeriods", "Period key, e.g. 2027-P01",
    "Twice-monthly reporting windows. Flows create submissions, send reminders and flag non-attestation from these dates.",
    "~24 rows per year", "Read: all app users. Edit: App Owner only.",
    [
        C("PeriodNumber_num", True, "Sequence number within the year."),
        C("PeriodLabel_text", True, "Friendly label shown in the app."),
        C("PeriodStartDate_date", True, "First day the check-in is open.", idx=True),
        C("DueDate_date", True, "Last day to submit without being Late."),
        C("PeriodStatus_choice", True, "Lifecycle state.", "PeriodStatus", default="Scheduled", idx=True),
        C("DatesConfirmed_bool", True, "FALSE until the cadence is confirmed by the stakeholder.", default="FALSE"),
        C("Notes_mtext", False, "Admin notes."),
    ],
))

LISTS.append(SpList(
    "EhrmChecklistCatalog", "Item number, e.g. 1.1",
    "Master list of checklist questions. The app renders the form from this list, so wording or gating changes need no app republish.",
    "19 rows (versioned)", "Read: all app users. Edit: App Owner only.",
    [
        C("ItemKey_text", True, "Stable key, e.g. ITM-1.1. Never reused.", idx=True, action="Enforce unique values"),
        C("SectionNumber_num", True, "1 = Clean Up CPRS Data, 2 = Lead the Change, 3 = Prepare Your Staff."),
        C("SectionName_text", True, "Section heading."),
        C("ItemText_mtext", True, "Question text shown to the Service Chief."),
        C("ValueKind_choice", True, "Extra value requested with the answer.", "ValueKind", default="None"),
        C("ValueLabel_text", False, "Prompt for the extra value, e.g. 'Current number'."),
        C("TargetValue_num", False, "Target for percent items (100)."),
        C("DataSourceUrl_url", False, "Link to the data source. The source form still shows [insert link]."),
        C("GateDate_date", False, "Item stays locked in the app until this date."),
        C("GateNote_text", False, "Message shown while the item is locked."),
        C("SbarTrigger_choice", True, "When this item opens the SBAR pop-up.", "SbarTrigger", default="No"),
        C("UsesWorkflowPlan_bool", False, "Item is answered from the Workflow Change Plan.", default="FALSE"),
        C("HelpText_mtext", False, "Clarifying text under the question."),
        C("SortOrder_num", True, "Display order."),
        C("CatalogVersion_text", True, "Catalog version this row belongs to.", default="v1.0"),
        C("IsActive_bool", True, "Soft delete.", default="TRUE", idx=True),
    ],
))

LISTS.append(SpList(
    "EhrmSubmissions", "SubmissionKey (PeriodKey | ServiceKey)",
    "One row per service per period (pre-created as Not Started by a flow). Holds attestation, roll-up counts, RAG, review and escalation state.",
    "~1,200 rows per year", "Item-level: service users read/edit own service rows; executives and App Owner read all.",
    [
        C("SubmissionKey_text", True, "PeriodKey|ServiceKey, unique.", idx=True, action="Enforce unique values"),
        C("PeriodKey_text", True, "Matches EhrmReportingPeriods.Title.", idx=True),
        C("ServiceKey_text", True, "Matches EhrmServices.ServiceKey_text.", idx=True),
        C("ServiceName_text", False, "Denormalized for Power BI."),
        C("SubmissionStatus_choice", True, "Workflow state.", "SubmissionStatus", default="Not Started", idx=True),
        C("DueDate_date", False, "Copied from the period."),
        C("ServiceChiefName_text", False, "Chief captured at attestation."),
        C("Submitter_person", False, "Account that pressed Submit.", action="Set Person column to people only"),
        C("SubmittedDateTime_dt", False, "Server time of submission."),
        C("IsLate_bool", False, "Submitted after DueDate.", default="FALSE"),
        C("AttestationAccepted_bool", False, "Attestation statement accepted.", default="FALSE"),
        C("AttestationText_mtext", False, "Exact statement shown at attestation time."),
        C("AttestedByName_text", False, "Typed name used as signature."),
        C("AttestedDateTime_dt", False, "Attestation timestamp."),
        C("YesCount_num", False, "Items answered Yes."),
        C("InProgressCount_num", False, "Items answered In Progress."),
        C("NoCount_num", False, "Items answered No."),
        C("NaCount_num", False, "Items answered N/A."),
        C("ApplicableItemCount_num", False, "Items open for entry this period (gated items excluded)."),
        C("PercentYes_num", False, "YesCount / (Applicable - N/A) x 100."),
        C("CriticalRiskCount_num", False, "Workflows rated Critical Risk."),
        C("MitigationCount_num", False, "Workflows rated Mitigation Required."),
        C("OverallRag_choice", False, "Rolled-up rating.", "OverallRag", default="Not Rated"),
        C("SbarRequired_bool", False, "At least one SBAR is required.", default="FALSE"),
        C("SbarCompleted_bool", False, "All required SBARs submitted.", default="FALSE"),
        C("ReviewStatus_choice", False, "Executive review state.", "ReviewStatus", default="Not Reviewed"),
        C("ReviewedBy_person", False, "Reviewer.", action="Set Person column to people only"),
        C("ReviewedDateTime_dt", False, "Review timestamp."),
        C("ReviewerNotes_mtext", False, "Executive notes."),
        C("ReminderCount_num", False, "Reminders sent.", default="0"),
        C("LastReminderDateTime_dt", False, "Last reminder time."),
        C("EscalatedToExecutive_bool", False, "Non-compliance escalated.", default="FALSE"),
        C("EscalationDateTime_dt", False, "Escalation time."),
        C("CatalogVersion_text", False, "Catalog version used."),
        C("AppVersion_text", False, "App version used."),
    ],
    sample={"Title": "2027-P00|SVC-000", "SubmissionKey_text": "2027-P00|SVC-000", "PeriodKey_text": "2027-P00",
            "ServiceKey_text": "SVC-000", "ServiceName_text": SAMPLE_TAG, "SubmissionStatus_choice": "Not Started",
            "IsLate_bool": False, "AttestationAccepted_bool": False, "OverallRag_choice": "Not Rated",
            "SbarRequired_bool": False, "SbarCompleted_bool": False, "ReviewStatus_choice": "Not Reviewed",
            "ReminderCount_num": 0, "EscalatedToExecutive_bool": False},
))

LISTS.append(SpList(
    "EhrmChecklistResponses", "ResponseKey (SubmissionKey | ItemNumber)",
    "One row per checklist item per submission. Kept separate from the submission so Power BI can trend each item across periods.",
    "~23,000 rows per year", "Item-level: same rule as EhrmSubmissions.",
    [
        C("ResponseKey_text", True, "SubmissionKey|ItemNumber, unique.", idx=True, action="Enforce unique values"),
        C("SubmissionKey_text", True, "Parent submission.", idx=True),
        C("PeriodKey_text", True, "Denormalized for filtering.", idx=True),
        C("ServiceKey_text", True, "Denormalized for filtering.", idx=True),
        C("ItemNumber_text", True, "Matches EhrmChecklistCatalog.Title.", idx=True),
        C("SectionNumber_num", False, "1-3."),
        C("ResponseValue_choice", False, "Yes / In Progress / No / N/A.", "ResponseValue"),
        C("NumericValue_num", False, "Count or percentage reported in the last column of the form."),
        C("StatusNotes_mtext", False, "Status, actions, or support needed."),
        C("PreviousResponse_choice", False, "Answer in the prior period.", "ResponseValue"),
        C("PreviousNumericValue_num", False, "Value in the prior period."),
        C("Trend_choice", False, "Computed change vs prior period.", "Trend"),
        C("TriggeredSbar_bool", False, "This answer opened the SBAR pop-up.", default="FALSE"),
    ],
    sample={"Title": "2027-P00|SVC-000|1.1", "ResponseKey_text": "2027-P00|SVC-000|1.1",
            "SubmissionKey_text": "2027-P00|SVC-000", "PeriodKey_text": "2027-P00", "ServiceKey_text": "SVC-000",
            "ItemNumber_text": "1.1", "SectionNumber_num": 1, "ResponseValue_choice": "Yes", "NumericValue_num": 0,
            "StatusNotes_mtext": SAMPLE_TAG, "TriggeredSbar_bool": False},
))

LISTS.append(SpList(
    "EhrmWorkflowChanges", "Short workflow name",
    "Workflow Change Plan. One living row per workflow per service (max 10 per service), re-confirmed in each submission rather than re-typed.",
    "~500 rows", "Item-level: service users read/edit own service rows; executives and App Owner read all.",
    [
        C("WorkflowKey_text", True, "ServiceKey|WorkflowNumber, unique.", idx=True, action="Enforce unique values"),
        C("ServiceKey_text", True, "Owning service.", idx=True),
        C("ServiceName_text", False, "Denormalized for Power BI."),
        C("WorkflowNumber_num", True, "1-10 within the service."),
        C("WorkflowArea_choice", False, "Grouping for roll-up.", "WorkflowArea"),
        C("CurrentWorkflow_mtext", True, "What stops."),
        C("FederalEhrWorkflow_mtext", True, "What starts in the Federal EHR."),
        C("StaffAffected_text", False, "Roles affected."),
        C("Rating_choice", True, "Ready / Mitigation Required / Critical Risk.", "Rating", idx=True),
        C("PreviousRating_choice", False, "Rating before the last change.", "Rating"),
        C("RatingChangedDate_date", False, "When the rating last changed."),
        C("OptionsConsidered_mtext", False, "Options and what each needs in training, time and staffing."),
        C("DecisionAndPlan_mtext", False, "Chosen option and plan to train, practice and communicate."),
        C("OwnerName_text", False, "Named lead."),
        C("Owner_person", False, "Owner account.", action="Set Person column to people only"),
        C("DueDate_date", False, "Date the plan is in place."),
        C("WorkflowStatus_choice", True, "Progress.", "WorkflowStatus", default="Not Started"),
        C("SbarRequired_bool", False, "True when Critical Risk.", default="FALSE"),
        C("SbarId_text", False, "Linked SBAR."),
        C("LastConfirmedPeriodKey_text", False, "Last period the chief re-confirmed this row."),
        C("IsExample_bool", False, "The form's worked example. Hide in the app.", default="FALSE"),
        C("IsActive_bool", True, "Soft delete.", default="TRUE", idx=True),
    ],
    sample={"Title": "Physician follow-up scheduling (example)", "WorkflowKey_text": "SVC-000|1",
            "ServiceKey_text": "SVC-000", "ServiceName_text": SAMPLE_TAG, "WorkflowNumber_num": 1,
            "WorkflowArea_choice": "Scheduling",
            "CurrentWorkflow_mtext": "Physicians schedule follow-up appointments themselves.",
            "FederalEhrWorkflow_mtext": "The physician role does not include scheduling. Scheduling requires a scheduling role.",
            "StaffAffected_text": "Physicians, schedulers", "Rating_choice": "Mitigation Required",
            "OptionsConsidered_mtext": "1. Request scheduling roles for physicians (more training). 2. Schedulers book appointments. 3. Add schedulers to assist.",
            "WorkflowStatus_choice": "Planning", "SbarRequired_bool": False, "IsExample_bool": True, "IsActive_bool": True},
))

LISTS.append(SpList(
    "EhrmSbarReports", "SBAR ID, e.g. SBAR-0001",
    "SBAR pop-up reports opened by critical findings, with executive acknowledgement and resolution tracking.",
    "~100 rows", "Read/create: service users for own service; executives and App Owner read/edit all.",
    [
        C("ServiceKey_text", True, "Reporting service.", idx=True),
        C("ServiceName_text", False, "Denormalized for Power BI."),
        C("PeriodKey_text", False, "Period the finding was raised."),
        C("SubmissionKey_text", False, "Parent submission."),
        C("TriggerSource_choice", True, "What opened the SBAR.", "TriggerSource"),
        C("RelatedItemNumber_text", False, "Checklist item that triggered it."),
        C("RelatedWorkflowKey_text", False, "Workflow that triggered it."),
        C("Severity_choice", True, "Impact.", "Severity", default="High"),
        C("Situation_mtext", True, "S - what is happening now."),
        C("Background_mtext", True, "B - relevant context."),
        C("Assessment_mtext", True, "A - what you think the problem is."),
        C("Recommendation_mtext", True, "R - what you need."),
        C("SupportNeeded_mtext", False, "Specific support requested."),
        C("SubmittedBy_person", False, "Account that filed it.", action="Set Person column to people only"),
        C("SubmittedByName_text", False, "Display name."),
        C("SubmittedDateTime_dt", False, "Filed time."),
        C("SbarStatus_choice", True, "Resolution state.", "SbarStatus", default="Submitted", idx=True),
        C("AssignedExecutive_person", False, "Executive owning the response.", action="Set Person column to people only"),
        C("AcknowledgedDateTime_dt", False, "Executive acknowledgement time."),
        C("TargetResolutionDate_date", False, "Target date."),
        C("ResolvedDate_date", False, "Actual resolution date."),
        C("ExecutiveResponse_mtext", False, "Leadership response."),
        C("ResolutionNotes_mtext", False, "How it was resolved."),
        C("EscalationLevel_num", False, "0 = none.", default="0"),
    ],
    sample={"Title": "SBAR-0000", "ServiceKey_text": "SVC-000", "ServiceName_text": SAMPLE_TAG,
            "TriggerSource_choice": "Manual", "Severity_choice": "Moderate", "Situation_mtext": SAMPLE_TAG,
            "Background_mtext": SAMPLE_TAG, "Assessment_mtext": SAMPLE_TAG, "Recommendation_mtext": SAMPLE_TAG,
            "SbarStatus_choice": "Submitted", "EscalationLevel_num": 0},
))

LISTS.append(SpList(
    "EhrmAuditLog", "Event ID (timestamp + sequence)",
    "Append-only audit trail of app and flow activity.",
    "~20,000+ rows per year", "Create: all app users and flows. Read: App Owner and executives. No edit/delete for anyone else.",
    [
        C("EventDateTime_dt", True, "Event time (Eastern).", idx=True),
        C("EventType_choice", True, "Event category.", "EventType", idx=True),
        C("EventSource_choice", True, "Where it originated.", "EventSource"),
        C("ActorName_text", False, "Who did it."),
        C("ActorEmail_text", False, "Actor UPN (stays in SharePoint only; never commit)."),
        C("ServiceKey_text", False, "Service context.", idx=True),
        C("PeriodKey_text", False, "Period context."),
        C("SubmissionKey_text", False, "Submission context."),
        C("RecordList_text", False, "List of the affected record."),
        C("RecordId_num", False, "SharePoint ID of the affected record."),
        C("FieldName_text", False, "Field changed."),
        C("OldValue_mtext", False, "Previous value."),
        C("NewValue_mtext", False, "New value."),
        C("AppVersion_text", False, "App version."),
        C("Details_mtext", False, "Free text / error message."),
    ],
    sample={"Title": "EVT-00000000-0000", "EventDateTime_dt": "2027-01-01 00:00", "EventType_choice": "Other",
            "EventSource_choice": "Manual Admin", "ActorName_text": SAMPLE_TAG},
))

LISTS.append(SpList(
    "EhrmAppConfig", "Config key",
    "Key/value settings, attestation wording and help text, so they can change without republishing the app.",
    "~25 rows", "Read: all app users. Edit: App Owner only.",
    [
        C("ConfigValue_mtext", True, "Value."),
        C("ConfigGroup_choice", True, "Grouping.", "ConfigGroup"),
        C("ValueType_choice", True, "How to read the value.", "ConfigValueType", default="Text"),
        C("Description_text", False, "What it controls."),
        C("IsActive_bool", True, "Soft delete.", default="TRUE"),
    ],
))


# ---------- seed data ----------
def catalog_rows() -> list[dict]:
    s1, s2, s3 = "Clean Up CPRS Data", "Lead the Change", "Prepare Your Staff"
    cnt = "Record the current number."
    pct = "Target: 100 percent. Record the current percentage."
    items = [
        # num, section, sname, text, kind, label, target, gate, gatenote, sbar, wf, help
        ("1.1", 1, s1, "Is the number of outstanding CPRS alerts in your service decreasing?", "Count", "Current number", None, None, "", "No", False, cnt),
        ("1.2", 1, s1, "Is the number of open encounters in your service decreasing?", "Count", "Current number", None, None, "", "No", False, cnt),
        ("1.3", 1, s1, "Is the number of return-to-clinic (RTC) orders whose Patient Indicated Date (PID) has passed decreasing?", "Count", "Current number", None, None, "", "No", False, "These orders are scheduled or closed according to scheduling policy. " + cnt),
        ("1.4", 1, s1, "Is the number of open Veteran appointment requests and Veteran online requests decreasing?", "Count", "Current number", None, None, "", "No", False, "Requests are closed when there is evidence the Veteran has been seen by the provider. " + cnt),
        ("2.1", 2, s2, "Are your subject matter experts (SMEs) attending every Oracle Health solution meeting that affects your service?", "None", "", None, None, "", "No", False, ""),
        ("2.3", 2, s2, "Are your SMEs bringing what they learn in each meeting back to you and to your staff?", "None", "", None, None, "", "No", False, "Source form has no item 2.2 (open question)."),
        ("2.4", 2, s2, "Have you listed every workflow that will stop, start, or change for your service on the Workflow Change Plan?", "None", "", None, None, "", "No", True, ""),
        ("2.5", 2, s2, "Does every workflow on the Workflow Change Plan have a rating and a documented plan to prepare staff, with an owner and a due date?", "None", "", None, None, "", "No", True, "Rated Ready, Mitigation Required, and Critical Risk."),
        ("2.6", 2, s2, "Have all Critical Risk workflows been reported through SBAR?", "None", "", None, None, "", "On Critical Risk", True, "Answering No while a Critical Risk workflow exists opens the SBAR pop-up (rule to be confirmed)."),
        ("2.7", 2, s2, "Does every pool, worklist, and referral queue in your service have a named owner?", "None", "", None, None, "", "No", False, "A pool is a shared inbox every member can see and work. A worklist is a list of items, such as referrals, that staff work through."),
        ("2.8", 2, s2, "Are your super users providing ongoing communication and support within the service and regularly bringing information about changes back to the team?", "None", "", None, None, "", "No", False, ""),
        ("2.9", 2, s2, "Has protected time been provided for staff to train and practice?", "None", "", None, None, "", "No", False, ""),
        ("2.10", 2, s2, "Have you identified staff who are resistant to change or who do not attend required training and meetings, and addressed it?", "None", "", None, None, "", "No", False, ""),
        ("3.1", 3, s3, "What percentage of staff have completed instructor-led training requirements?", "Percent", "Current percentage", 100, date(2027, 1, 11), "Do not enter until January 11, 2027.", "No", False, pct),
        ("3.2", 3, s3, "Have all staff signed up for a Sign-On or Favorites Fair?", "Percent", "Current percentage", 100, None, "", "No", False, pct),
        ("3.3", 3, s3, "Have all staff attended a Sign-On or Favorites Fair?", "Percent", "Current percentage", 100, date(2027, 2, 22), "Do not enter until February 22, 2027.", "No", False, pct),
        ("3.4", 3, s3, "Are your super users and staff practicing in the sandbox, learning labs, or site demos?", "Text", "Practice plan", None, date(2027, 1, 12), "Do not enter until after January 11, 2027.", "No", False, "Describe the practice plan."),
        ("3.5", 3, s3, "Has every staff member's role assignment been verified as correct?", "None", "", None, None, "", "No", False, ""),
    ]
    out = []
    for i, (n, sec, sn, txt, kind, lbl, tgt, gate, gnote, sbar, wf, hlp) in enumerate(items, 1):
        out.append({"Title": n, "ItemKey_text": f"ITM-{n}", "SectionNumber_num": sec, "SectionName_text": sn,
                    "ItemText_mtext": txt, "ValueKind_choice": kind, "ValueLabel_text": lbl,
                    "TargetValue_num": tgt, "GateDate_date": gate, "GateNote_text": gnote,
                    "SbarTrigger_choice": sbar, "UsesWorkflowPlan_bool": wf, "HelpText_mtext": hlp,
                    "SortOrder_num": i, "CatalogVersion_text": "v1.0", "IsActive_bool": True})
    return out


def period_rows(year: int = 2027) -> list[dict]:
    out, n = [], 0
    for m in range(1, 13):
        for d in (4, 19):
            n += 1
            start = date(year, m, d)
            due = start + timedelta(days=6)
            key = f"{year}-P{n:02d}"
            out.append({"Title": key, "PeriodNumber_num": n,
                        "PeriodLabel_text": f"{start:%b} {d} - {due:%b} {due.day}, {year}",
                        "PeriodStartDate_date": start, "DueDate_date": due,
                        "PeriodStatus_choice": "Scheduled", "DatesConfirmed_bool": False,
                        "Notes_mtext": "Proposed dates - confirm cadence with stakeholder." if n == 1 else ""})
    return out


def config_rows() -> list[dict]:
    r = [
        ("GoLiveDate", "2027-01-04", "General", "Date", "Federal EHR go-live date at Hines."),
        ("FirstCheckInDate", "2027-01-04", "General", "Date", "First attestation date."),
        ("CheckInsPerMonth", "2", "General", "Number", "Twice-monthly cadence."),
        ("AppName", "578 EHRM Readiness Tracker", "General", "Text", "Display name."),
        ("AttestationStatement", "I attest that this checklist accurately reflects my service's readiness for the Federal EHR as of the date below.", "Attestation", "Text", "Exact attestation text stored with each submission."),
        ("HelpWorkflowRatings", "Ready means staff can use the workflow as designed once trained. Mitigation Required means a known issue exists and requires a documented mitigation plan. Critical Risk means a showstopper.", "Help Text", "Text", "Rating definitions."),
        ("HelpPoolsWorklists", "A pool is a shared inbox that every member can see and work. A worklist is a list of items, such as referrals, that staff work through.", "Help Text", "Text", "Pool/worklist definitions."),
        ("HelpHowToUse", "Each Service Chief completes this checklist and attests to it twice a month. Record numbers or percentages in the value box so results can be compared from one report to the next. Keep the Workflow Change Plan current.", "Help Text", "Text", "How-to-use text."),
        ("ReminderDaysBeforeDue", "2", "Notifications", "Number", "Days before DueDate to send first reminder."),
        ("EscalateDaysAfterDue", "1", "Notifications", "Number", "Days after DueDate to escalate non-attestation to executives."),
        ("ExecutiveDistributionNote", "Use the executive group mailbox/security group; do not store individual emails here.", "Notifications", "Text", "Placeholder."),
        ("RagYellowBelowPercentYes", "90", "Thresholds", "Number", "PROPOSED: below this percent Yes = Yellow."),
        ("RagRedBelowPercentYes", "70", "Thresholds", "Number", "PROPOSED: below this percent Yes = Red."),
    ]
    return [{"Title": k, "ConfigValue_mtext": v, "ConfigGroup_choice": g, "ValueType_choice": t,
             "Description_text": d, "IsActive_bool": True} for k, v, g, t, d in r]


def service_rows() -> list[dict]:
    from buildServiceRoster import build_units  # deferred: buildServiceRoster imports this module
    return [u.to_sp_row() for u in build_units()]


def seeded(lst: SpList) -> list[dict]:
    return {"EhrmChecklistCatalog": catalog_rows, "EhrmReportingPeriods": period_rows,
            "EhrmAppConfig": config_rows, "EhrmServices": service_rows}.get(lst.name, lambda: [])()


def rows_for(lst: SpList) -> list[dict]:
    rows = seeded(lst)
    if not rows and lst.sample:
        rows = [lst.sample]
    return rows


def validate() -> list[str]:
    errs = []
    for lst in LISTS:
        names = ["Title"]
        for c in lst.cols:
            names.append(c.name)
            if len(c.name) > 32:
                errs.append(f"{lst.name}.{c.name} exceeds 32 chars")
            if c.suffix not in TYPES:
                errs.append(f"{lst.name}.{c.name} bad suffix")
            if c.suffix == "choice" and c.choices not in CHOICES:
                errs.append(f"{lst.name}.{c.name} missing choice set")
        if len(set(names)) != len(names):
            errs.append(f"{lst.name} duplicate columns")
        for r in rows_for(lst):
            for k, v in r.items():
                if k not in names:
                    errs.append(f"{lst.name} row has unknown column {k}")
                elif isinstance(v, str) and len(v) > 255 and not k.endswith("_mtext"):
                    errs.append(f"{lst.name}.{k} value exceeds 255 chars: {r.get('Title')}")
        keys = [r.get("Title") for r in rows_for(lst)]
        if lst.name == "EhrmServices" and len(set(keys)) != len(keys):
            errs.append("EhrmServices has duplicate Title values")
    return errs
