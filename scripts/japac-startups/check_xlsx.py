#!/usr/bin/env python3
"""Recalculate the workbook with LibreOffice and prove it matches the Python engine line by line.

Usage: python3 check_xlsx.py [path.xlsx] [--ctrl attr=R3,retain=0,l1=1,l2=1,l3=1,gcr=1]
With --ctrl, a copy of the workbook has its Control cells set to those values before recalculation, and the engine runs
with the same controls. Exit code 1 on any formula error or any mismatch above tolerance.
"""
from __future__ import annotations

import glob
import json
import os
import subprocess
import sys

from openpyxl import load_workbook

sys.path.insert(0, os.path.dirname(__file__))
import model as M  # noqa: E402

ARGS = [a for a in sys.argv[1:] if not a.startswith("--ctrl")]
CTRL = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--ctrl=")), None)
XLSX = ARGS[0] if ARGS else os.path.join(M.ROOT, "public", "japac-startups", "japac-startup-ai-model.xlsx")
RECALC = glob.glob("/root/.claude/skills/**/xlsx/scripts/recalc.py", recursive=True)


def apply_ctrl(P):
    ctrl = M.ctrl_default(P)
    if not CTRL:
        return XLSX, ctrl
    import shutil
    import tempfile
    from openpyxl import load_workbook as lw
    kv = dict(x.split("=") for x in CTRL.split(","))
    cells = {"attr": "B4", "retain": "B5", "l1": "B6", "l2": "B7", "l3": "B8"}
    tmp = os.path.join(tempfile.mkdtemp(), "check.xlsx")
    shutil.copy(XLSX, tmp)
    wb = lw(tmp)
    ws = wb["Control"]
    for k, val in kv.items():
        if k == "attr":
            ws[cells[k]] = int(val[1])
            ctrl["attr"] = val
        elif k == "retain":
            ws[cells[k]] = int(val)
            ctrl["retain_grad"] = bool(int(val))
        elif k in ("l1", "l2", "l3"):
            ws[cells[k]] = int(val)
            ctrl[f"gcr_{k}"] = bool(int(val))
    wb.save(tmp)
    return tmp, ctrl


def main() -> int:
    if not RECALC:
        print("recalc.py not found")
        return 1
    P = M.load_params(local=None)
    xlsx, ctrl = apply_ctrl(P)
    out = subprocess.run([sys.executable, RECALC[0], xlsx, "180"], capture_output=True, text=True)
    try:
        rep = json.loads(out.stdout)
    except Exception:
        print(out.stdout[-2000:], out.stderr[-2000:])
        return 1
    print("recalc:", {k: rep.get(k) for k in ("status", "total_formulas", "total_errors")})
    if rep.get("status") != "success":
        print(json.dumps(rep.get("error_summary", rep), indent=1)[:3000])
        return 1
    wb = load_workbook(xlsx, data_only=True)
    bad = 0
    for si, s in enumerate(M.SCEN):
        res = M.run(P, s, ctrl)
        eng = {l["id"]: l for l in res["lines"]}
        ws = wb[["Calc_Cons", "Calc_Base", "Calc_Aggr"][si]]
        start = next(r for r in range(1, ws.max_row + 1) if str(ws[f"A{r}"].value or "").startswith("LINES"))
        seen = 0
        for r in range(start + 2, ws.max_row + 1):
            lid = ws[f"A{r}"].value
            if not lid:
                continue
            seen += 1
            l = eng.get(lid)
            if l is None:
                print("line missing in engine:", lid)
                bad += 1
                continue
            for i, col in enumerate("RSTU"):
                x = ws[f"{col}{r}"].value or 0.0
                y = l["count"][i]
                if abs(x - y) > max(1e-6, 1e-6 * abs(y)):
                    print(f"{s} {lid} counted[{i}] xlsx={x:.6f} engine={y:.6f}")
                    bad += 1
        if seen != len(eng):
            print(f"{s}: xlsx lines {seen} vs engine lines {len(eng)}")
            bad += 1
        # headline totals
        sm = wb["Summary"]
        row = 6 + si * 2
        for i, col in enumerate("CDEF"):
            x = sm[f"{col}{row}"].value or 0.0
            if abs(x - res["total"][i]) > 1e-6 * max(1, abs(res["total"][i])):
                print(f"{s} summary total[{i}] xlsx={x} engine={res['total'][i]}")
                bad += 1
        tr = M.tiers(P, res)
        tw = wb["Tiers"]
        for b, name in enumerate([t[0] for t in M.TIERS]):
            x = tw[f"{'BCD'[si]}{5 + b}"].value or 0.0
            y = tr["count"][name]
            if abs(x - y) > 1e-6 * max(1, abs(y)):
                print(f"{s} tier {name} xlsx={x} engine={y}")
                bad += 1
        cc = M.concentration(P, res)
        cw = wb["Concentration"]
        for k, rr in (("top10", 5), ("top25", 6)):
            x = cw[f"{'BCD'[si]}{rr}"].value or 0.0
            if abs(x - cc[k]) > 1e-6:
                print(f"{s} {k} xlsx={x} engine={cc[k]}")
                bad += 1
    print("mismatches:", bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
