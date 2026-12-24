"""Builds trackers/DPC_PLATE_MAGNET_STATUS.xlsx: starting point (plate) and magnets, old and new sites."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sites import OLD_HW
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import FormulaRule

OUT = sys.argv[1] if len(sys.argv) > 1 else "trackers/DPC_PLATE_MAGNET_STATUS.xlsx"
# New sites: DPC_MASTER_SHEET.xlsx tab New_Site_Track / DPC_ALL_SITES_UPDATE NEW_SITES (2026-12-14)
NEW = [
 ("Hirmi", "YES", "NO", "New software v0.8 installed 30 Nov; commissioning open"),
 ("Gujarat (GCW)", "YES", "YES", "Magnets installed 8/12/2026; completed 02/11/2026"),
 ("Rawan 2", "NO", "NO", "Hardware installed; view installation complete 24/12/2026"),
 ("Rajshree", "NO", "NO", "Yellow paint needed on the plate; light register and net guard removal pending"),
 ("Dhar 2", "NO", "NO", "Hardware installation in progress"),
 ("Pentnikota 1", "NO", "NO", "View installation complete 24/12/2026; 6 mm lens ordered 14/12/2026"),
 ("Pentnikota 2", "NO", "NO", "View installation complete 24/12/2026; 6 mm lens ordered 14/12/2026"),
 ("Dala", "NO", "NO", "Working on view setup"),
 ("Nathdwara (line 1)", "NO", "NO", "Line 1 view installation complete 24/12/2026"),
 ("Aditya", "NO", "NO", "View installation complete 24/12/2026"),
 ("Vikram 1", "NO", "NO", "Hardware location to be decided"),
 ("Vikram 2", "NO", "NO", "Hardware location to be decided"),
 ("Vikram 3", "NO", "NO", "Hardware location to be decided"),
]
AR = "Arial"; thin = Side(style="thin", color="BFBFBF"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
H = Font(name=AR, bold=True, color="FFFFFF"); N = Font(name=AR, size=10); NB = Font(name=AR, size=10, bold=True)
WR = Alignment(wrap_text=True, vertical="top")
wb = Workbook(); ws = wb.active; ws.title = "Plate & Magnet"
ws["A1"] = "DPC – Starting point (plate) and magnet status"; ws["A1"].font = Font(name=AR, bold=True, size=14)
ws["A2"] = "As of 24 Dec 2026. Old sites: DPC master sheet (project details tab), confirmed by Purushottam. New sites: New_Site_Track / all-sites update (14 Dec)."
ws["A2"].font = Font(name=AR, size=9, italic=True)
for col, w in zip("ABCDE", [7, 22, 16, 16, 62]): ws.column_dimensions[col].width = w

def cell(r, c, v, f=N, fill=None):
    x = ws.cell(row=r, column=c, value=v); x.font = f; x.alignment = WR; x.border = BOX
    if fill: x.fill = PatternFill("solid", fgColor=fill)
    return x

def section(r, title, rows, colour):
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=5)
    cell(r, 1, title, Font(name=AR, bold=True, size=11, color="FFFFFF"), colour)
    for i, h in enumerate(["Sr.No", "Site", "Starting point", "Magnet", "Remark"], 1): cell(r + 1, i, h, H, "1F4E78")
    for i, (site, plate, mag, rem) in enumerate(rows):
        rr = r + 2 + i
        for c, v in enumerate([i + 1, site, plate, mag, rem], 1): cell(rr, c, v)
    a, b = r + 2, r + 1 + len(rows)
    ws.conditional_formatting.add(f"C{a}:D{b}", FormulaRule(formula=[f'LEFT(C{a},3)="YES"'], fill=PatternFill("solid", fgColor="C6EFCE")))
    ws.conditional_formatting.add(f"C{a}:D{b}", FormulaRule(formula=[f'LEFT(C{a},2)="NO"'], fill=PatternFill("solid", fgColor="FFC7CE")))
    return a, b

o1, o2 = section(4, "OLD SITES", [(s, p, m, i if i != "-" else "") for s, p, m, i in OLD_HW], "2F5597")
n0 = o2 + 3
n1, n2 = section(n0, "NEW SITES", NEW, "C55A11")
s0 = n2 + 3
cell(s0, 2, "Summary", NB, "D9E1F2")
for i, h in enumerate(["Sites", "Plate pending", "Magnet pending"], 3): cell(s0, i, h, NB, "D9E1F2")
for k, (lab, a, b) in enumerate([("Old sites", o1, o2), ("New sites", n1, n2)]):
    r = s0 + 1 + k
    cell(r, 2, lab, NB); cell(r, 3, f"=COUNTA(B{a}:B{b})")
    cell(r, 4, f'=COUNTIF(C{a}:C{b},"NO*")'); cell(r, 5, f'=COUNTIF(D{a}:D{b},"NO*")')
r = s0 + 3; cell(r, 2, "Total", NB)
for c in "CDE": cell(r, " ABCDE".index(c), f"=SUM({c}{s0+1}:{c}{s0+2})", NB)
ws.freeze_panes = "A4"
wb.save(OUT); print("saved", OUT)
