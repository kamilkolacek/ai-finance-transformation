"""Build the toolkit's Excel workbooks with working formulas.

Usage: python3 scripts/build_workbooks.py
Then recalculate cached values (optional, for previewers): LibreOffice or open in Excel.
"""
import os
import random

from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = "Arial"
NAVY = "1F3864"
HEAD = Font(name=F, bold=True, color="FFFFFF", size=10)
HEAD_FILL = PatternFill("solid", fgColor=NAVY)
TITLE = Font(name=F, bold=True, size=14, color=NAVY)
SUB = Font(name=F, italic=True, size=9, color="595959")
BODY = Font(name=F, size=10)
BOLD = Font(name=F, size=10, bold=True)
INPUT = Font(name=F, size=10, color="0000FF")
LINK = Font(name=F, size=10, color="008000")
YELLOW = PatternFill("solid", fgColor="FFFF00")
BAND = PatternFill("solid", fgColor="F2F5FA")
THIN = Side(style="thin", color="BFBFBF")
BOX = Border(top=THIN, bottom=THIN, left=THIN, right=THIN)
WRAP = Alignment(wrap_text=True, vertical="top")
USD = '$#,##0;($#,##0);"-"'
NUM = '#,##0;(#,##0);"-"'
PCT = '0.0%;(0.0%);"-"'
DATE = "yyyy-mm-dd"


def title(ws, text, sub):
    ws["A1"] = text
    ws["A1"].font = TITLE
    ws["A2"] = sub
    ws["A2"].font = SUB


def header(ws, row, cols, widths=None):
    for i, c in enumerate(cols, 1):
        cell = ws.cell(row=row, column=i, value=c)
        cell.font = HEAD
        cell.fill = HEAD_FILL
        cell.alignment = Alignment(wrap_text=True, vertical="center")
        cell.border = BOX
    if widths:
        for i, w in enumerate(widths, 1):
            ws.column_dimensions[get_column_letter(i)].width = w
    ws.row_dimensions[row].height = 32


def body(ws, r0, r1, c1, wrap=True):
    for r in range(r0, r1 + 1):
        for c in range(1, c1 + 1):
            cell = ws.cell(row=r, column=c)
            cell.border = BOX
            if cell.font is None or cell.font.name != F:
                cell.font = BODY
            if wrap:
                cell.alignment = WRAP


def font_all(ws):
    for row in ws.iter_rows():
        for cell in row:
            if cell.font and cell.font.name != F:
                cell.font = Font(name=F, size=cell.font.size or 10, bold=cell.font.bold,
                                 italic=cell.font.italic, color=cell.font.color)


def legend(ws, row, lines):
    for i, line in enumerate(lines):
        c = ws.cell(row=row + i, column=1, value=line)
        c.font = SUB


# ---------------------------------------------------------------- business case
def business_case():
    wb = Workbook()
    ws = wb.active
    ws.title = "README"
    title(ws, "AI Finance Transformation: Business Case Model",
          "Northwind Cloud, Inc. (fictional example). All figures are illustrative assumptions to replace with your Day-30 baseline.")
    rows = [
        ("How to use", ""),
        ("1", "Edit the blue inputs with yellow fill on the Assumptions sheet (rates, costs)."),
        ("2", "Edit the blue inputs on the Use Cases sheet (baseline hours, reductions, start month, costs)."),
        ("3", "Read results on the Summary sheet. Everything else is calculated."),
        ("Color key", ""),
        ("Blue text", "Hardcoded input you can change"),
        ("Black text", "Formula"),
        ("Green text", "Link to another sheet"),
        ("Yellow fill", "Key assumption"),
        ("Value logic", "Value = hours released x loaded hourly cost. Released hours are redeployed (no headcount cut assumed), so value is capacity, not cash savings, unless hiring is avoided."),
    ]
    for i, (a, b) in enumerate(rows, 4):
        ws.cell(row=i, column=1, value=a).font = BOLD
        ws.cell(row=i, column=2, value=b).font = BODY
    ws.column_dimensions["A"].width = 16
    ws.column_dimensions["B"].width = 110

    a = wb.create_sheet("Assumptions")
    title(a, "Assumptions", "Blue = input. Year 1 starts at program launch (Month 1).")
    header(a, 4, ["Assumption", "Year 1", "Year 2", "Year 3", "Unit", "Note"], [40, 14, 14, 14, 12, 60])
    data = [
        ("Loaded cost per finance hour", 85, 88, 91, "$/hour", "Salary, benefits and overhead; 3.5% annual increase"),
        ("Productive hours per FTE per year", 1800, 1800, 1800, "hours", "Used to convert hours to FTE equivalents"),
        ("Finance headcount", 130, 136, 142, "FTE", "Context for capacity share"),
        ("Core program team (FTE)", 7, 4, 3, "FTE", "Program lead, builders, data engineer, controls lead, change lead"),
        ("Loaded cost per core team FTE", 220000, 227000, 234000, "$/FTE", "Blended loaded cost"),
        ("Incremental AI licenses and platform", 250000, 320000, 340000, "$", "AI add-ons for close, EPM and enterprise LLM seats; consumption"),
        ("System integrator and vendor services", 300000, 120000, 60000, "$", "Configuration, bake-offs, integration"),
        ("Training and change management", 60000, 30000, 20000, "$", "Courses, champion program, materials"),
        ("Contingency on costs", 0.15, 0.10, 0.10, "%", "Applied to all program costs"),
    ]
    for i, row in enumerate(data, 5):
        for j, v in enumerate(row, 1):
            c = a.cell(row=i, column=j, value=v)
            c.border = BOX
            c.font = INPUT if 2 <= j <= 4 else BODY
            if 2 <= j <= 4:
                c.fill = YELLOW
                c.number_format = PCT if row[4] == "%" else (USD if row[4].startswith("$") else NUM)
    a.freeze_panes = "B5"

    u = wb.create_sheet("Use Cases")
    title(u, "Use cases: hours released and costs",
          "Blue = input. Year 1 hours = baseline x Year 1 reduction x months live in Year 1 (13 - start month).")
    cols = ["#", "Use case", "Wave", "Baseline hours per month", "Reduction in Year 1 (while ramping)",
            "Steady-state reduction (Years 2 to 3)", "Start month (1 to 12)", "Hours released Y1",
            "Hours released Y2", "Hours released Y3", "Value Y1 ($)", "Value Y2 ($)", "Value Y3 ($)",
            "One-time build cost ($)", "Annual run cost ($)"]
    header(u, 4, cols, [4, 42, 7, 13, 14, 14, 11, 12, 12, 12, 13, 13, 13, 13, 13])
    cases = [
        ("Reconciliations and transaction matching", 1, 2000, 0.30, 0.50, 4, 60000, 40000),
        ("Flux and variance commentary drafts", 1, 700, 0.35, 0.55, 4, 40000, 15000),
        ("Journal entry anomaly review (100% of entries)", 1, 300, 0.20, 0.40, 3, 50000, 20000),
        ("AP invoice capture, coding and PO matching", 1, 2400, 0.25, 0.50, 6, 80000, 60000),
        ("Finance knowledge assistant", 1, 1500, 0.10, 0.20, 2, 15000, 10000),
        ("BvA and management pack commentary", 2, 800, 0.20, 0.35, 8, 40000, 15000),
        ("Driver-based forecast (shadow, then live)", 2, 900, 0.10, 0.25, 9, 90000, 30000),
        ("Accrual estimates with thresholds", 2, 400, 0.15, 0.35, 10, 50000, 15000),
        ("13-week cash forecast with AR prediction", 2, 300, 0.15, 0.30, 10, 60000, 20000),
    ]
    first = 5
    for i, cse in enumerate(cases):
        r = first + i
        name, wave, base, y1, ss, start, build, run = cse
        vals = [i + 1, name, wave, base, y1, ss, start]
        for j, v in enumerate(vals, 1):
            c = u.cell(row=r, column=j, value=v)
            c.font = INPUT if j >= 3 else BODY
        u.cell(row=r, column=8, value=f"=D{r}*E{r}*MAX(0,13-G{r})")
        u.cell(row=r, column=9, value=f"=D{r}*F{r}*12")
        u.cell(row=r, column=10, value=f"=D{r}*F{r}*12")
        u.cell(row=r, column=11, value=f"=H{r}*Assumptions!$B$5")
        u.cell(row=r, column=12, value=f"=I{r}*Assumptions!$C$5")
        u.cell(row=r, column=13, value=f"=J{r}*Assumptions!$D$5")
        u.cell(row=r, column=14, value=build).font = INPUT
        u.cell(row=r, column=15, value=run).font = INPUT
        for c in range(8, 14):
            u.cell(row=r, column=c).font = BODY
    last = first + len(cases) - 1
    tr = last + 1
    u.cell(row=tr, column=2, value="Total").font = BOLD
    for c in range(4, 16):
        if c in (5, 6, 7):
            continue
        col = get_column_letter(c)
        u.cell(row=tr, column=c, value=f"=SUM({col}{first}:{col}{last})").font = BOLD
    for r in range(first, tr + 1):
        for c in range(1, 16):
            cell = u.cell(row=r, column=c)
            cell.border = BOX
            if c in (5, 6):
                cell.number_format = PCT
            elif c in (4, 8, 9, 10):
                cell.number_format = NUM
            elif c >= 11:
                cell.number_format = USD
            if cell.font.name != F:
                cell.font = BODY
            cell.alignment = Alignment(wrap_text=(c == 2), vertical="top")
    u.cell(row=tr + 2, column=2, value="Baseline hours, reductions and costs are illustrative; replace them with diagnostic results.").font = SUB
    u.freeze_panes = "C5"

    s = wb.create_sheet("Summary")
    title(s, "Summary: three-year view", "All cells are formulas. Green = linked from another sheet.")
    header(s, 4, ["Line", "Year 1", "Year 2", "Year 3", "3-year total"], [44, 15, 15, 15, 16])
    T = tr  # totals row on Use Cases
    lines = [
        ("Hours released", f"='Use Cases'!H{T}", f"='Use Cases'!I{T}", f"='Use Cases'!J{T}", NUM, LINK),
        ("FTE equivalent released", "=B5/Assumptions!B6", "=C5/Assumptions!C6", "=D5/Assumptions!D6", '0.0', BODY),
        ("Share of finance capacity released", "=B6/Assumptions!B7", "=C6/Assumptions!C7", "=D6/Assumptions!D7", PCT, BODY),
        ("Value of capacity released ($)", f"='Use Cases'!K{T}", f"='Use Cases'!L{T}", f"='Use Cases'!M{T}", USD, LINK),
        ("Core team cost ($)", "=Assumptions!B8*Assumptions!B9", "=Assumptions!C8*Assumptions!C9", "=Assumptions!D8*Assumptions!D9", USD, BODY),
        ("Licenses and platform ($)", "=Assumptions!B10", "=Assumptions!C10", "=Assumptions!D10", USD, LINK),
        ("Integrator and vendor services ($)", "=Assumptions!B11", "=Assumptions!C11", "=Assumptions!D11", USD, LINK),
        ("Training and change ($)", "=Assumptions!B12", "=Assumptions!C12", "=Assumptions!D12", USD, LINK),
        ("Use-case build costs ($)", f"='Use Cases'!N{T}", "0", "0", USD, LINK),
        ("Use-case run costs ($)", f"='Use Cases'!O{T}*0.5", f"='Use Cases'!O{T}", f"='Use Cases'!O{T}", USD, LINK),
        ("Contingency ($)", "=SUM(B9:B14)*Assumptions!B13", "=SUM(C9:C14)*Assumptions!C13", "=SUM(D9:D14)*Assumptions!D13", USD, BODY),
        ("Total program cost ($)", "=SUM(B9:B15)", "=SUM(C9:C15)", "=SUM(D9:D15)", USD, BOLD),
        ("Net value ($)", "=B8-B16", "=C8-C16", "=D8-D16", USD, BOLD),
        ("Cumulative net value ($)", "=B17", "=B18+C17", "=C18+D17", USD, BODY),
        ("Return on cost", "=IF(B16=0,0,B17/B16)", "=IF(C16=0,0,C17/C16)", "=IF(D16=0,0,D17/D16)", PCT, BODY),
    ]
    for i, (lbl, b, c, d, fmt, fnt) in enumerate(lines, 5):
        s.cell(row=i, column=1, value=lbl).font = BOLD if fnt == BOLD else BODY
        for j, f in enumerate((b, c, d), 2):
            v = 0 if f == "0" else f
            cell = s.cell(row=i, column=j, value=v)
            cell.font = fnt
            cell.number_format = fmt
        tot = s.cell(row=i, column=5)
        if lbl in ("FTE equivalent released", "Share of finance capacity released", "Return on cost", "Cumulative net value ($)"):
            tot.value = None
        else:
            tot.value = f"=SUM(B{i}:D{i})"
            tot.number_format = fmt
            tot.font = BOLD if fnt == BOLD else BODY
        for col in range(1, 6):
            s.cell(row=i, column=col).border = BOX
    s.cell(row=20, column=1, value="Three-year return on cost").font = BOLD
    s.cell(row=20, column=2, value="=IF(E16=0,0,E17/E16)").number_format = PCT
    s.cell(row=21, column=1, value="Payback").font = BOLD
    s.cell(row=21, column=2, value='=IF(B18>=0,"Year 1",IF(C18>=0,"Year 2",IF(D18>=0,"Year 3","Beyond Year 3")))')
    for r in (20, 21):
        s.cell(row=r, column=2).font = BOLD
        for col in (1, 2):
            s.cell(row=r, column=col).border = BOX
    s.cell(row=23, column=1, value="Year 1 run costs are halved because most use cases go live mid-year.").font = SUB
    s.cell(row=24, column=1, value="Value is capacity released, not cash: it becomes cash only through avoided hiring as the company grows.").font = SUB
    font_all(wb["Assumptions"])
    wb.move_sheet("Summary", offset=-2)
    path = os.path.join(ROOT, "01-strategy", "business-case-model.xlsx")
    wb.save(path)
    return path


# ---------------------------------------------------------------- AI inventory
def inventory():
    wb = Workbook()
    ws = wb.active
    ws.title = "Inventory"
    title(ws, "AI Inventory Register: Finance",
          "Northwind Cloud, Inc. (fictional example). One row per AI use case or tool. Blue = input; dropdowns on Tier, ICFR, Stage, Review level and Status.")
    cols = ["ID", "Use case", "Business owner", "Process", "Tool / vendor", "Model and version",
            "Tier", "ICFR in scope", "Related SOX controls", "Highest data class", "Stage",
            "Go-live date", "Review level", "Last evaluation date", "Last evaluation result",
            "Next review due", "Incidents (year to date)", "Runbook", "Status"]
    header(ws, 4, cols, [8, 34, 18, 22, 24, 22, 7, 9, 14, 13, 18, 12, 16, 12, 13, 12, 10, 34, 11])
    rows = [
        ("AI-001", "Bank and intercompany matching", "Controller", "Cash and intercompany reconciliation", "BlackLine", "Vendor-managed; pinned at go-live", "1", "Yes", "R2R-04, R2R-07", "Confidential", "Supervised production", "2027-05-03", "100% review", "2027-06-05", "Pass", 0, "05-runbooks/account-reconciliation", "Active"),
        ("AI-002", "Journal entry anomaly review", "CAO", "Journal entry review", "Snowflake Cortex + Claude Enterprise", "Claude (pinned)", "1", "Yes", "R2R-02", "Confidential", "Supervised production", "2027-04-02", "100% review", "2027-06-04", "Pass", 0, "", "Active"),
        ("AI-003", "Flux commentary drafts", "Controller", "Flux review", "Claude Enterprise", "Claude (pinned)", "2", "No", "", "Confidential", "Supervised production", "2027-05-04", "100% review", "2027-06-05", "Pass", 1, "05-runbooks/flux-commentary", "Active"),
        ("AI-004", "AP invoice capture and coding", "VP Accounting Ops", "Procure to pay", "NetSuite embedded AI", "Vendor-managed", "1", "Yes", "P2P-03", "Confidential", "Shadow run", "", "Not relied on", "2027-06-03", "Iterate", 0, "", "Active"),
        ("AI-005", "Finance knowledge assistant", "Controller", "Policy and research", "Claude Enterprise", "Claude (current)", "3", "No", "", "Internal", "Scale and monitor", "2027-03-01", "Self-review", "2027-05-15", "Pass", 0, "", "Active"),
    ]
    for i, row in enumerate(rows, 5):
        for j, v in enumerate(row, 1):
            c = ws.cell(row=i, column=j, value=v)
            c.font = INPUT
    # Add blank input rows
    last = 54
    for r in range(5, last + 1):
        ws.cell(row=r, column=16, value=f'=IF(N{r}="","",N{r}+IF(G{r}="1",30,IF(G{r}="2",90,180)))')
        ws.cell(row=r, column=16).font = BODY
        for c in (12, 14, 16):
            ws.cell(row=r, column=c).number_format = DATE
    # Convert ISO strings to dates
    import datetime as dt
    for r in range(5, 10):
        for c in (12, 14):
            v = ws.cell(row=r, column=c).value
            if isinstance(v, str) and v:
                ws.cell(row=r, column=c).value = dt.date.fromisoformat(v)
    body(ws, 5, last, len(cols))
    dvs = [
        ("G", '"1,2,3"'), ("H", '"Yes,No"'),
        ("J", '"Public,Internal,Confidential,Restricted"'),
        ("K", '"Intake,Define,Build and evaluate,Shadow run,Supervised production,Scale and monitor,Retired"'),
        ("M", '"100% review,Risk-based sampling,Self-review,Not relied on"'),
        ("O", '"Pass,Iterate,Fail"'), ("S", '"Active,Paused,Retired"'),
    ]
    for col, lst in dvs:
        dv = DataValidation(type="list", formula1=lst, allow_blank=True)
        ws.add_data_validation(dv)
        dv.add(f"{col}5:{col}{last}")
    ws.conditional_formatting.add(f"P5:P{last}", FormulaRule(formula=[f'AND(P5<>"",P5<TODAY())'], fill=PatternFill("solid", fgColor="F8CBAD")))
    ws.cell(row=4, column=16).comment = Comment("Formula: last evaluation date + 30 days (Tier 1), 90 days (Tier 2) or 180 days (Tier 3). Red when overdue.", "Toolkit")
    ws.freeze_panes = "C5"
    ws.auto_filter.ref = f"A4:S{last}"

    s = wb.create_sheet("Summary")
    title(s, "Inventory summary", "All cells are formulas.")
    header(s, 4, ["Stage", "Tier 1", "Tier 2", "Tier 3", "Total"], [26, 10, 10, 10, 10])
    stages = ["Intake", "Define", "Build and evaluate", "Shadow run", "Supervised production", "Scale and monitor", "Retired"]
    for i, st in enumerate(stages, 5):
        s.cell(row=i, column=1, value=st).font = BODY
        for j, t in enumerate(("1", "2", "3"), 2):
            s.cell(row=i, column=j, value=f'=COUNTIFS(Inventory!$K$5:$K${last},$A{i},Inventory!$G$5:$G${last},"{t}")')
        s.cell(row=i, column=5, value=f"=SUM(B{i}:D{i})")
    tr = 5 + len(stages)
    s.cell(row=tr, column=1, value="Total").font = BOLD
    for j in range(2, 6):
        col = get_column_letter(j)
        s.cell(row=tr, column=j, value=f"=SUM({col}5:{col}{tr - 1})").font = BOLD
    body(s, 5, tr, 5, wrap=False)
    s.cell(row=tr + 2, column=1, value="Use cases in ICFR scope").font = BOLD
    s.cell(row=tr + 2, column=2, value=f'=COUNTIF(Inventory!$H$5:$H${last},"Yes")')
    s.cell(row=tr + 3, column=1, value="Reviews overdue").font = BOLD
    s.cell(row=tr + 3, column=2, value=f'=COUNTIFS(Inventory!$P$5:$P${last},"<"&TODAY(),Inventory!$S$5:$S${last},"Active")')
    s.cell(row=tr + 4, column=1, value="Incidents year to date").font = BOLD
    s.cell(row=tr + 4, column=2, value=f"=SUM(Inventory!$Q$5:$Q${last})")
    for r in range(tr + 2, tr + 5):
        for c in (1, 2):
            s.cell(row=r, column=c).border = BOX
            if s.cell(row=r, column=c).font.name != F:
                s.cell(row=r, column=c).font = BODY
    path = os.path.join(ROOT, "02-governance", "ai-inventory-register.xlsx")
    wb.save(path)
    return path


# ---------------------------------------------------------------- RCM
def rcm():
    wb = Workbook()
    ws = wb.active
    ws.title = "RCM"
    title(ws, "AI Risk and Control Matrix: Finance",
          "Northwind Cloud, Inc. (fictional example). Scores: likelihood x impact, each 1 to 5. Rating: High 15+, Medium 8 to 14, Low under 8. Blue = input.")
    cols = ["Risk ID", "Process / use case", "Risk description", "AI risk category", "Inherent likelihood (1-5)",
            "Inherent impact (1-5)", "Inherent score", "Inherent rating", "Control ID", "Control description",
            "Preventive / detective", "Manual / automated", "Frequency", "Key control?", "Control owner",
            "Evidence", "Test procedure", "Residual likelihood (1-5)", "Residual impact (1-5)",
            "Residual score", "Residual rating"]
    header(ws, 4, cols, [8, 22, 40, 16, 10, 10, 9, 10, 10, 44, 12, 12, 11, 8, 18, 30, 40, 10, 10, 9, 10])
    R = [
        ("Reconciliation matching", "AI proposes a false match that hides a reconciling item", "Inaccurate output", 3, 5, "AIC-01", "Preparer reviews and accepts or rejects every proposed match before certifying; reviewer re-performs 5 accepted matches per reconciliation", "Detective", "Manual", "Monthly", "Yes", "Assistant Controller", "Match history with accept/reject user and timestamp; reviewer notes", "Select 25 reconciliations; inspect evidence that every AI match was accepted by the preparer; re-perform 5 matches each", 1, 5),
        ("Reconciliation matching", "Preparers accept AI matches without real review", "Automation bias", 3, 5, "AIC-02", "Quarterly seeded false matches inserted into queues; results reported to the Controller and Internal Audit", "Detective", "Manual", "Quarterly", "Yes", "Program lead", "Seeding log and results", "Inspect seeding log for 2 quarters; confirm all seeded items were caught or followed up", 2, 4),
        ("Flux commentary", "Draft explanation states the wrong driver and is passed to leadership", "Inaccurate output", 3, 3, "AIC-03", "Account owner edits and signs off each comment; edit level recorded; Controller reviews material accounts", "Detective", "Manual", "Monthly", "No", "Controller", "Commentary with editor, edit level, sign-off", "Select 2 months; trace 15 comments to sign-off and supporting GL detail", 1, 3),
        ("Journal entry review", "Anomaly model misses an unusual entry", "Inaccurate output", 2, 4, "AIC-04", "Existing JE approval control unchanged; anomaly review is a detective aid; quarterly recall test on known exceptions", "Detective", "IT-dependent manual", "Quarterly", "No", "CAO", "Recall test results", "Inspect recall test results; confirm threshold of 95% met or remediated", 1, 4),
        ("AP invoice coding", "AI miscodes GL account or cost center, misstating expense", "Inaccurate output", 3, 3, "AIC-05", "Coding above $10,000 or low confidence routed to AP reviewer; PO match unchanged", "Preventive", "IT-dependent manual", "Daily", "Yes", "AP Manager", "Routing rules config; review queue log", "Inspect configuration; select 25 invoices above threshold and confirm review", 1, 3),
        ("All Tier 1 use cases", "Vendor changes model and output quality changes", "Model drift", 3, 4, "AIC-06", "Model versions pinned where possible; vendor change notices tracked; evaluation set rerun before any version change is accepted", "Preventive", "Manual", "Per change", "Yes", "Agent owner", "Change tickets with regression results", "Select all model changes in period; inspect regression results and approval", 1, 4),
        ("All Tier 1 use cases", "Prompt or configuration changed without testing", "Change management", 2, 4, "AIC-07", "Prompt and configuration changes follow ITGC change management with regression test and business owner approval", "Preventive", "Manual", "Per change", "Yes", "IT change manager", "Change tickets; repository history", "Compare repository history to change tickets; inspect approvals", 1, 4),
        ("All Tier 1 use cases", "AI output cannot be reproduced for the auditor", "Non-reproducibility", 3, 3, "AIC-08", "Inputs, outputs, model version and sign-off captured at run time and retained 7 years", "Preventive", "Automated", "Each run", "Yes", "Agent owner", "Run logs; retention settings", "Select 10 runs; retrieve inputs, outputs, version and sign-off", 1, 3),
        ("All agents", "Agent has more access than needed or breaks segregation of duties", "Access", 2, 5, "AIC-09", "Agents use least-privilege service accounts with read-only default; no posting or payment rights; quarterly access review", "Preventive", "Manual", "Quarterly", "Yes", "IT security", "Access review sign-off", "Inspect service account permissions and quarterly review", 1, 5),
        ("All Tier 1 use cases", "Incomplete or wrong input data produces wrong output", "Data quality", 3, 4, "AIC-10", "Automated completeness checks (row counts, control totals) before each run; run blocked on failure", "Preventive", "Automated", "Each run", "Yes", "Data engineer", "Check results in run log", "Inspect check configuration; select 10 runs and confirm checks passed or runs were blocked", 1, 4),
        ("Vendor-hosted AI", "Vendor or model provider controls fail", "Vendor", 2, 4, "AIC-11", "Annual SOC 1 Type II review covering AI features, carve-outs and CUECs; compensating controls documented", "Detective", "Manual", "Annually", "Yes", "Controller", "SOC review memo", "Inspect SOC review memo and CUEC mapping", 1, 4),
        ("All use cases", "Use case enters production without scope assessment", "Governance", 2, 4, "AIC-12", "AI inventory reconciled to production systems quarterly; every Tier 1 use case has signed ICFR scope assessment", "Detective", "Manual", "Quarterly", "Yes", "Program lead", "Inventory reconciliation; signed assessments", "Reconcile inventory to system list; inspect assessments for Tier 1", 1, 4),
    ]
    first = 5
    for i, row in enumerate(R):
        r = first + i
        proc, desc, cat, li, im, cid, cdesc, pd, ma, fr, key, own, ev, test, rl, ri = row
        vals = {1: f"AIR-{i+1:02d}", 2: proc, 3: desc, 4: cat, 5: li, 6: im, 9: cid, 10: cdesc, 11: pd,
                12: ma, 13: fr, 14: key, 15: own, 16: ev, 17: test, 18: rl, 19: ri}
        for c, v in vals.items():
            ws.cell(row=r, column=c, value=v).font = INPUT
        ws.cell(row=r, column=7, value=f"=E{r}*F{r}")
        ws.cell(row=r, column=8, value=f'=IF(G{r}>=15,"High",IF(G{r}>=8,"Medium","Low"))')
        ws.cell(row=r, column=20, value=f"=R{r}*S{r}")
        ws.cell(row=r, column=21, value=f'=IF(T{r}>=15,"High",IF(T{r}>=8,"Medium","Low"))')
        for c in (7, 8, 20, 21):
            ws.cell(row=r, column=c).font = BODY
    last = first + len(R) - 1
    body(ws, first, last, len(cols))
    for col in ("H", "U"):
        rng = f"{col}{first}:{col}{last}"
        ws.conditional_formatting.add(rng, CellIsRule(operator="equal", formula=['"High"'], fill=PatternFill("solid", fgColor="F8CBAD")))
        ws.conditional_formatting.add(rng, CellIsRule(operator="equal", formula=['"Medium"'], fill=PatternFill("solid", fgColor="FFE699")))
        ws.conditional_formatting.add(rng, CellIsRule(operator="equal", formula=['"Low"'], fill=PatternFill("solid", fgColor="C6E0B4")))
    for col in ("E", "F", "R", "S"):
        dv = DataValidation(type="whole", operator="between", formula1="1", formula2="5")
        ws.add_data_validation(dv)
        dv.add(f"{col}{first}:{col}{last + 30}")
    ws.freeze_panes = "D5"
    ws.auto_filter.ref = f"A4:U{last}"

    s = wb.create_sheet("Heat Map")
    title(s, "Risk summary", "Counts by rating. All cells are formulas.")
    header(s, 4, ["Rating", "Inherent", "Residual"], [16, 12, 12])
    for i, rt in enumerate(("High", "Medium", "Low"), 5):
        s.cell(row=i, column=1, value=rt).font = BODY
        s.cell(row=i, column=2, value=f'=COUNTIF(RCM!$H${first}:$H${last},A{i})')
        s.cell(row=i, column=3, value=f'=COUNTIF(RCM!$U${first}:$U${last},A{i})')
    s.cell(row=8, column=1, value="Total").font = BOLD
    s.cell(row=8, column=2, value="=SUM(B5:B7)").font = BOLD
    s.cell(row=8, column=3, value="=SUM(C5:C7)").font = BOLD
    s.cell(row=9, column=1, value="Key controls").font = BOLD
    s.cell(row=9, column=2, value=f'=COUNTIF(RCM!$N${first}:$N${last},"Yes")')
    body(s, 5, 9, 3, wrap=False)
    s.cell(row=11, column=1, value="Scores are illustrative. Agree likelihood and impact scales with Internal Audit before use.").font = SUB
    path = os.path.join(ROOT, "03-controls", "ai-risk-control-matrix.xlsx")
    wb.save(path)
    return path


# ---------------------------------------------------------------- shadow run
def shadow():
    wb = Workbook()
    ws = wb.active
    ws.title = "Instructions"
    title(ws, "Shadow-Run Comparison Workbook", "Northwind Cloud, Inc. (fictional example). Use case shown: bank transaction matching, one close.")
    steps = [
        "1. Set thresholds on the Settings sheet (blue inputs with yellow fill).",
        "2. Paste one row per item into Comparison columns A to F: the human result and the AI result for the same item.",
        "3. For every row marked Differ, choose a classification in column H and add a note.",
        "4. Read the pass/fail result on the Summary sheet. Investigate every material AI error before the gate.",
        "Example rows are illustrative and should be replaced with your close data.",
    ]
    for i, t in enumerate(steps, 4):
        ws.cell(row=i, column=1, value=t).font = BODY
    ws.column_dimensions["A"].width = 110

    st = wb.create_sheet("Settings")
    title(st, "Settings", "Blue = input.")
    header(st, 4, ["Setting", "Value", "Note"], [36, 14, 50])
    settings = [("Materiality threshold ($)", 50000, USD, "A false match at or above this amount is a kill criterion"),
                ("Agreement rate threshold", 0.98, PCT, "Share of items where AI and human agree, or differences are acceptable"),
                ("AI precision threshold", 0.98, PCT, "Share of items where the AI was right"),
                ("Maximum material AI errors", 0, NUM, "Usually zero")]
    for i, (k, v, fmt, n) in enumerate(settings, 5):
        st.cell(row=i, column=1, value=k).font = BODY
        c = st.cell(row=i, column=2, value=v)
        c.font = INPUT
        c.fill = YELLOW
        c.number_format = fmt
        st.cell(row=i, column=3, value=n).font = SUB
        for col in (1, 2, 3):
            st.cell(row=i, column=col).border = BOX

    c = wb.create_sheet("Comparison")
    title(c, "Line-by-line comparison", "Blue = input. Columns G, I and J are formulas.")
    cols = ["Item ID", "Entity", "Account", "Amount ($)", "Human result (matched to)", "AI result (matched to)",
            "Agree?", "Classification of difference", "Material?", "AI error?", "Notes"]
    header(c, 4, cols, [12, 10, 12, 14, 22, 22, 9, 24, 10, 10, 40])
    random.seed(7)
    rows = []
    for n in range(1, 251):
        amt = round(random.choice([random.uniform(500, 9000), random.uniform(9000, 60000), random.uniform(60000, 250000)]), 2)
        ref = f"GL-{20000 + n * 7}"
        rows.append([f"BNK-{n:04d}", random.choice(["US01", "UK02", "DE03"]), "1010-Cash", amt, ref, ref, "", ""])
    # Seed differences
    rows[5][5] = "Unmatched"; rows[5][7] = "AI error"; rows[5][3] = 4200.00
    rows[12][5] = "GL-20999"; rows[12][7] = "Human error"
    rows[19][4] = "Unmatched"; rows[19][7] = "Acceptable difference"
    rows[27][5] = "GL-21544"; rows[27][7] = "AI error"; rows[27][3] = 7350.25
    rows[33][5] = "Unmatched"; rows[33][7] = "Data issue"
    notes = {5: "AI missed a partial payment pair", 12: "Preparer matched the wrong duplicate amount; AI correct", 19: "Timing difference; AI matched to next-day entry, accepted",
             27: "AI matched to a reversal; preparer rejected", 33: "Bank line missing reference field"}
    first = 5
    for i, row in enumerate(rows):
        r = first + i
        for j, v in enumerate(row[:6], 1):
            cell = c.cell(row=r, column=j, value=v)
            cell.font = INPUT
        c.cell(row=r, column=4).number_format = '$#,##0.00'
        c.cell(row=r, column=7, value=f'=IF(A{r}="","",IF(E{r}=F{r},"Agree","Differ"))').font = BODY
        if row[7]:
            c.cell(row=r, column=8, value=row[7]).font = INPUT
        c.cell(row=r, column=9, value=f'=IF(A{r}="","",IF(ABS(D{r})>=Settings!$B$5,"Yes","No"))').font = BODY
        c.cell(row=r, column=10, value=f'=IF(A{r}="","",IF(H{r}="AI error","Yes","No"))').font = BODY
        if i in notes:
            c.cell(row=r, column=11, value=notes[i]).font = INPUT
    last = first + 400
    body(c, first, first + len(rows) - 1, len(cols), wrap=False)
    for r in range(first + len(rows), last + 1):
        c.cell(row=r, column=7, value=f'=IF(A{r}="","",IF(E{r}=F{r},"Agree","Differ"))')
        c.cell(row=r, column=9, value=f'=IF(A{r}="","",IF(ABS(D{r})>=Settings!$B$5,"Yes","No"))')
        c.cell(row=r, column=10, value=f'=IF(A{r}="","",IF(H{r}="AI error","Yes","No"))')
        c.cell(row=r, column=4).number_format = '$#,##0.00'
    dv = DataValidation(type="list", formula1='"AI error,Human error,Acceptable difference,Data issue"', allow_blank=True)
    c.add_data_validation(dv)
    dv.add(f"H{first}:H{last}")
    c.conditional_formatting.add(f"G{first}:G{last}", CellIsRule(operator="equal", formula=['"Differ"'], fill=PatternFill("solid", fgColor="FFE699")))
    c.conditional_formatting.add(f"A{first}:K{last}", FormulaRule(formula=[f'AND($J{first}="Yes",$I{first}="Yes")'], fill=PatternFill("solid", fgColor="F8CBAD")))
    c.freeze_panes = "B5"
    c.auto_filter.ref = f"A4:K{last}"

    s = wb.create_sheet("Summary")
    title(s, "Shadow-run summary", "All cells are formulas.")
    header(s, 4, ["Measure", "Value", "Threshold", "Result"], [40, 14, 14, 12])
    rng = lambda col: f"Comparison!${col}${first}:${col}${last}"
    lines = [
        ("Items compared", f'=COUNTA({rng("A")})', None, None, NUM),
        ("Items where AI and human agree", f'=COUNTIF({rng("G")},"Agree")', None, None, NUM),
        ("Differences", f'=COUNTIF({rng("G")},"Differ")', None, None, NUM),
        ("Differences not yet classified", f'=COUNTIFS({rng("G")},"Differ",{rng("H")},"")', 0, "=IF(B8<=C8,\"Pass\",\"Fail\")", NUM),
        ("AI errors", f'=COUNTIF({rng("J")},"Yes")', None, None, NUM),
        ("Human errors found by the AI", f'=COUNTIF({rng("H")},"Human error")', None, None, NUM),
        ("Material AI errors", f'=COUNTIFS({rng("J")},"Yes",{rng("I")},"Yes")', "=Settings!B8", "=IF(B11<=C11,\"Pass\",\"Fail\")", NUM),
        ("Agreement rate (incl. acceptable differences)", f'=IF(B5=0,0,(B6+COUNTIF({rng("H")},"Acceptable difference"))/B5)', "=Settings!B6", "=IF(B12>=C12,\"Pass\",\"Fail\")", PCT),
        ("AI precision (items where AI was right)", "=IF(B5=0,0,(B5-B9)/B5)", "=Settings!B7", "=IF(B13>=C13,\"Pass\",\"Fail\")", PCT),
    ]
    for i, (lbl, v, th, res, fmt) in enumerate(lines, 5):
        s.cell(row=i, column=1, value=lbl).font = BODY
        s.cell(row=i, column=2, value=v).number_format = fmt
        if th is not None:
            cc = s.cell(row=i, column=3, value=th)
            cc.number_format = fmt
            cc.font = LINK if isinstance(th, str) else INPUT
            s.cell(row=i, column=4, value=res).font = BOLD
        for col in range(1, 5):
            s.cell(row=i, column=col).border = BOX
            if s.cell(row=i, column=col).font.name != F:
                s.cell(row=i, column=col).font = BODY
    s.cell(row=15, column=1, value="Overall gate result").font = BOLD
    s.cell(row=15, column=4, value='=IF(COUNTIF(D5:D13,"Fail")=0,"Pass","Fail")').font = BOLD
    for col in range(1, 5):
        s.cell(row=15, column=col).border = BOX
    s.conditional_formatting.add("D5:D15", CellIsRule(operator="equal", formula=['"Pass"'], fill=PatternFill("solid", fgColor="C6E0B4")))
    s.conditional_formatting.add("D5:D15", CellIsRule(operator="equal", formula=['"Fail"'], fill=PatternFill("solid", fgColor="F8CBAD")))
    wb.move_sheet("Summary", offset=-2)
    path = os.path.join(ROOT, "04-delivery", "shadow-run-workbook.xlsx")
    wb.save(path)
    return path


if __name__ == "__main__":
    for fn in (business_case, inventory, rcm, shadow):
        print(fn())
