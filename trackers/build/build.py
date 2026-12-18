import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sites import *
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.comments import Comment

OUT = sys.argv[1] if len(sys.argv) > 1 else "trackers/DPC_SITE_TRACKER.xlsx"
AR = "Arial"
H = Font(name=AR, bold=True, color="FFFFFF"); HF = PatternFill("solid", fgColor="1F4E78")
T = Font(name=AR, bold=True, size=14); N = Font(name=AR, size=10); NB = Font(name=AR, size=10, bold=True)
LINK = Font(name=AR, size=10, color="0563C1", underline="single")
thin = Side(style="thin", color="BFBFBF"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
WR = Alignment(wrap_text=True, vertical="top")
STAT = ["COMPLETE", "IN_PROGRESS", "PENDING", "BLOCKED", "N/A", "[fill in]"]
FILLS = {"COMPLETE": "C6EFCE", "IN": "FFEB9C", "PENDING": "EDEDED", "BLOCKED": "FFC7CE", "[fill": "FFFF00", "Sent": "FFEB9C", "power": "FFC7CE"}

def colour(ws, rng):
    for key, col in FILLS.items():
        first = rng.split(":")[0].replace("$", "")
        ws.conditional_formatting.add(rng, FormulaRule(formula=[f'LEFT({first},{len(key)})="{key}"'], fill=PatternFill("solid", fgColor=col)))

def header(ws, row, cols, widths=None):
    for i, c in enumerate(cols, 1):
        x = ws.cell(row=row, column=i, value=c); x.font = H; x.fill = HF; x.alignment = Alignment(wrap_text=True, vertical="center"); x.border = BOX
    if widths:
        for i, w in enumerate(widths, 1): ws.column_dimensions[ws.cell(row=1, column=i).column_letter].width = w

def put(ws, r, c, v, font=N):
    x = ws.cell(row=r, column=c, value=v); x.font = font; x.alignment = WR; x.border = BOX; return x

wb = Workbook()
rd = wb.active; rd.title = "README"
sm = wb.create_sheet("SUMMARY")
STEP0 = 20; STEPN = STEP0 + len(STEPS) - 1

# ---------- site tabs ----------
for site in SITES:
    ws = wb.create_sheet(site["tab"])
    ws.sheet_properties.tabColor = {"New software": "00B050", "New software rollout": "FFC000", "Old system": "8EA9DB", "New site rollout": "F4B084"}[site["group"]]
    ws["A1"] = f'{site["name"]} – DPC Deployment Timeline'; ws["A1"].font = T
    ws["A2"] = "Built 2026-12-18 from the repo and OneDrive sheets (see README). Yellow = [fill in]. Status list: " + ", ".join(STAT[:-1])
    ws["A2"].font = Font(name=AR, size=9, italic=True)
    x = ws["F1"]; x.value = "← SUMMARY"; x.hyperlink = "#'SUMMARY'!A1"; x.font = LINK
    facts = [("Site", site["name"]), ("Group", site["group"]), ("Current status", site["status"]),
             ("Software / release", site["software"]), ("Cameras", site["cameras"]), ("PLC", site["plc"]),
             ("Wheels per revolution", site["wheels"]), ("Model", site["model"]), ("Server", site["server"]),
             ("Open issues", site["issues"]), ("Next step", site["next"]), ("Last update seen", site["updated"]),
             ("Sources", site["src"]), ("In repo register", "Yes" if site["in_repo"] else "No"),
             ("Remote access logins", "DPC_MASTER_SHEET.xlsx: " + REMOTE.get(site["tab"], "not listed [fill in]"))]
    for i, (k, v) in enumerate(facts):
        r = 4 + i
        put(ws, r, 1, k, NB); ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=6)
        put(ws, r, 2, v)
    colour(ws, "B4:B18")
    header(ws, STEP0 - 1, ["Sr.No", "Work Description", "Datetime", "Status", "Remark", "Source"], [14, 52, 13, 15, 70, 22])
    for i, name in enumerate(STEPS):
        r = STEP0 + i; st = site["steps"].get(i, s())
        put(ws, r, 1, i + 1); put(ws, r, 2, name); put(ws, r, 3, st["date"] or "")
        put(ws, r, 4, st["status"]); put(ws, r, 5, st["remark"]); put(ws, r, 6, st["src"])
    colour(ws, f"D{STEP0}:D{STEPN}")
    dv = DataValidation(type="list", formula1='"' + ",".join(STAT) + '"', allow_blank=True); ws.add_data_validation(dv); dv.add(f"D{STEP0}:D{STEPN}")
    if site.get("book11"):
        r0 = STEPN + 3
        ws.cell(row=r0, column=1, value="Wheel Skidding Logic – Deployment Timeline Rawan (copied from Book 11.xlsx; statuses as recorded there, not updated since Aug 2026)").font = NB
        header(ws, r0 + 1, ["Sr.No", "Work Description", "Datetime", "Status", "Remark", "Source"])
        for j, (d, dt, stt, rem) in enumerate(BOOK11):
            r = r0 + 2 + j
            for c, v in enumerate([j + 1, d, dt, stt, rem, "B11"], 1): put(ws, r, c, v)
        colour(ws, f"D{r0+2}:D{r0+10}")
        dv.add(f"D{r0+2}:D{r0+10}")
    ws.freeze_panes = f"A{STEP0}"
    for r in range(4, 19): ws.row_dimensions[r].height = 28

# ---------- summary ----------
cols = ["Sr.No", "Site", "Group", "Current status", "Software / release", "Steps complete", "First open or unknown step",
        "Plate", "Magnet", "Wheel missing logic", "Wheel skidding logic", "Wheel counter", "Immediate mail", "PDF report",
        "Open issues", "Next step", "Wheels / rev", "Last update seen", "In repo", "Sources", "Remote access logins (DPC_MASTER_SHEET.xlsx)"]
sm["A1"] = "DPC sites – summary"; sm["A1"].font = T
sm["A2"] = "One row per site. Columns F and G are formulas that read each site tab; columns H to N are the feature statuses from the sheets (source in README)."
sm["A2"].font = Font(name=AR, size=9, italic=True)
HR = 4
header(sm, HR, cols, [6, 20, 18, 34, 22, 10, 34, 11, 11, 11, 14, 11, 11, 11, 44, 40, 16, 12, 8, 16, 40])
for i, site in enumerate(SITES):
    r = HR + 1 + i; t = f"'{site['tab']}'"; rng = f"{t}!$D${STEP0}:$D${STEPN}"
    put(sm, r, 1, i + 1)
    x = put(sm, r, 2, site["name"], LINK); x.hyperlink = f"#{t}!A1"
    put(sm, r, 3, site["group"]); put(sm, r, 4, site["status"]); put(sm, r, 5, site["software"])
    put(sm, r, 6, f'=COUNTIF({rng},"COMPLETE")&" / {len(STEPS)}"')
    put(sm, r, 7, f'=IFERROR(INDEX({t}!$B${STEP0}:$B${STEPN},MATCH(1,INDEX(({rng}<>"COMPLETE")*({rng}<>"N/A"),0),0)),"All complete")')
    f = site["feats"]
    for c, k in enumerate(["plate", "magnet", "wm", "skid", "counter", "mail", "pdf"], 8): put(sm, r, c, f[k])
    put(sm, r, 15, site["issues"]); put(sm, r, 16, site["next"]); put(sm, r, 17, site["wheels"])
    put(sm, r, 18, site["updated"]); put(sm, r, 19, "Yes" if site["in_repo"] else "No"); put(sm, r, 20, site["src"]); put(sm, r, 21, REMOTE.get(site["tab"], "not listed [fill in]"))
last = HR + len(SITES)
colour(sm, f"H{HR+1}:N{last}"); colour(sm, f"E{HR+1}:E{last}"); colour(sm, f"Q{HR+1}:Q{last}")
sm.freeze_panes = f"C{HR+1}"; sm.auto_filter.ref = f"A{HR}:U{last}"; colour(sm, f"U{HR+1}:U{last}")

# ---------- conflicts ----------
cf = wb.create_sheet("CONFLICTS & GAPS", 2)
cf["A1"] = "Where the sources disagree, and what is missing"; cf["A1"].font = T
header(cf, 3, ["Site", "Item", "Source A", "Source B", "Used / action"], [18, 34, 46, 46, 36])
for i, row in enumerate(CONFLICTS):
    for c, v in enumerate(row, 1): put(cf, 4 + i, c, v)
r = 6 + len(CONFLICTS)
cf.cell(row=r, column=1, value="Count of [fill in] cells per site tab").font = NB
header(cf, r + 1, ["Site", "[fill in] cells"])
for i, site in enumerate(SITES):
    rr = r + 2 + i; t = f"'{site['tab']}'"
    put(cf, rr, 1, site["name"]); put(cf, rr, 2, f'=COUNTIF({t}!$B$4:$F$18,"*[fill in]*")+COUNTIF({t}!$D${STEP0}:$D${STEPN},"[fill in]")')

# ---------- old sites hardware ----------
oh = wb.create_sheet("OLD SITES HARDWARE", 2)
oh["A1"] = "Old sites: starting point and magnets (the two global hardware gaps)"; oh["A1"].font = T
oh["A2"] = "Source: DPC_MASTER_SHEET.xlsx, tab MASTER SHEET DDPC PROJECT DETAI (Plates Status, Magnet Status; blank = not installed), confirmed by Purushottam 2026-12-18 for the five sites without a starting point."
oh["A2"].font = Font(name=AR, size=9, italic=True)
header(oh, 4, ["Site", "Starting point", "Magnets", "Site-specific hardware issue"], [22, 16, 16, 60])
for i, row in enumerate(OLD_HW):
    for c, v in enumerate(row, 1): put(oh, 5 + i, c, v)
e = 4 + len(OLD_HW)
for key, col in [("YES", "C6EFCE"), ("NO", "FFC7CE")]:
    oh.conditional_formatting.add(f"B5:C{e}", FormulaRule(formula=[f'LEFT(B5,{len(key)})="{key}"'], fill=PatternFill("solid", fgColor=col)))
put(oh, e + 2, 1, "Starting point installed", NB); put(oh, e + 2, 2, f'=COUNTIF(B5:B{e},"YES")&" / "&COUNTA(A5:A{e})', NB)
put(oh, e + 3, 1, "Magnets installed", NB); put(oh, e + 3, 2, f'=COUNTIF(C5:C{e},"YES")&" / "&COUNTA(A5:A{e})', NB)
oh.freeze_panes = "A5"

# ---------- Book 12 dispatch checklist template ----------
from book12 import BOOK12
dc = wb.create_sheet("DISPATCH CHECKLIST", 3)
dc["A1"] = "Pre-dispatch and site-acceptance checklist (template, copied from Book 12.xlsx)"; dc["A1"].font = T
dc["A2"] = "Not filled for any site yet: Book 12 has every item Pending and no site name. Copy this tab per site when a dispatch is planned. Some items (Docker, Java, YOLO, antivirus) may not apply to DPC: mark N/A."
dc["A2"].font = Font(name=AR, size=9, italic=True)
put(dc, 3, 1, "Site:", NB); put(dc, 3, 2, "[fill in]"); put(dc, 3, 3, "Version:", NB); put(dc, 3, 4, "[fill in]")
header(dc, 5, ["Sr No", "Stage", "Phase", "Activity", "Description", "Responsible", "Automation Script", "Verification", "Status", "Verified By", "Date", "Remarks"],
       [6, 13, 18, 30, 60, 18, 13, 11, 13, 14, 12, 30])
for i, row in enumerate(BOOK12):
    r = 6 + i
    for c, v in enumerate(row, 1): put(dc, r, c, int(v) if c == 1 else v)
    for c, v in [(9, "PENDING"), (10, ""), (11, ""), (12, "")]: put(dc, r, c, v)
end = 5 + len(BOOK12)
colour(dc, f"I6:I{end}"); colour(dc, "B3:D3")
dv2 = DataValidation(type="list", formula1='"' + ",".join(STAT) + '"', allow_blank=True); dc.add_data_validation(dv2); dv2.add(f"I6:I{end}")
put(dc, end + 2, 4, "Items complete", NB); put(dc, end + 2, 5, f'=COUNTIF(I6:I{end},"COMPLETE")&" / "&(COUNTA(A6:A{end})-COUNTIF(I6:I{end},"N/A"))', NB)
dc.freeze_panes = "E6"; dc.auto_filter.ref = f"A5:L{end}"

# ---------- README ----------
rd["A1"] = "DPC site tracker – Claude's working copy"; rd["A1"].font = T
lines = [
 "Purpose: one place for Claude to track where every DPC site stands. Built 2026-12-18. Not a replacement for the team's OneDrive sheets.",
 "Layout: SUMMARY lists every site (click a name to open its tab). Each site tab has a facts block and a 13-step timeline modelled on Book 11 (Sr.No, Work Description, Datetime, Status, Remark) plus a Source column.",
 "The 13 steps follow the repo's new-site checklist and Book 11: hardware, view, plate, magnets, PLC, server, data collection, annotation, model, new-software install, logic testing, client acceptance, final deployment.",
 "Old-system sites: steps 1 and 7-9 refer to the running old system; step 10 means migration to the new software.",
 "Rules: values only from the sources below; unknowns are '[fill in]' (yellow). No passwords, phone numbers or mail lists are copied here.",
 "Edit: change the Status (dropdown), Datetime, Remark and Source in the site tabs; SUMMARY columns F-G update themselves. Example row: 'STARTING-POINT PLATE | 2026-12-08 | COMPLETE | Plate installed during shutdown | Site engineer mail'.",
 "DISPATCH CHECKLIST tab: the 66-item pre-dispatch and site-acceptance checklist from Book 12, as a blank template to copy per site.",
 "Remote access: SUMMARY column U and each site tab say where the site's AnyDesk / NoMachine / web login sits in DPC_MASTER_SHEET.xlsx (AD = tab ANYDESK, NM = tab NOMACHINE CREDENTIALS, WEB = tab WEB CREDENTIALS, Excel row numbers as of 2026-12-18). Passwords are not copied here.",
 "", "Sources:"] + [f"  {k} = {v}" for k, v in SRC.items()] + [
 "  DMS sub-tabs used: MASTER SHEET DDPC PROJECT DETAI, New_Site_Track, WHEEL_COUNT, CameraInfo, camera_config_details, MODEL_IMPROVEMENT, CURRENT__ISSUE, BAGHA_MEETING.",
 "", "Status colours: green COMPLETE, amber IN_PROGRESS, grey PENDING, red BLOCKED, yellow [fill in]."]
for i, l in enumerate(lines): rd.cell(row=3 + i, column=1, value=l).font = N
r = 5 + len(lines)
rd.cell(row=r, column=1, value="Sites per group").font = NB
header(rd, r + 1, ["Group", "Sites"])
for i, g in enumerate(["New software", "New software rollout", "Old system", "New site rollout"]):
    put(rd, r + 2 + i, 1, g); put(rd, r + 2 + i, 2, f'=COUNTIF(SUMMARY!$C${HR+1}:$C${last},A{r+2+i})')
put(rd, r + 6, 1, "Total", NB); put(rd, r + 6, 2, f"=SUM(B{r+2}:B{r+5})", NB)
rd.column_dimensions["A"].width = 40; rd.column_dimensions["B"].width = 12
for ws in wb.worksheets:
    ws.sheet_view.zoomScale = 90
wb.save(OUT); print("saved", len(SITES), "sites")
