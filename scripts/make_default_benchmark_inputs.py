#!/usr/bin/env python3
"""Inputs of the second benchmark: new full-k defaults REGULARIZATION_RI 1E-6 and TIKHONOV 1E-6 (build pr3) against
the limit REGULARIZATION_RI = TIKHONOV = 1E-8, a TIKHONOV scan, RS_AO_RATIO 8, E(a) of Si and BN, and Si E(a) with
cc-pVQZ-GTH-HF at RI_AO_RATIO 3/4/5. Each setting is a case directory; each build runs in <case>/<build>/.
The build pr3 in a case without explicit keywords uses the new defaults.
SiC is run with SCF EPS_EIGVAL 1E-7 in all settings: with 1E-11 the overlap eigenvalue 1.09E-8 of cc-pVTZ-GTH-HF in SiC
(condition number 1.1E9) keeps the SCF residual at 1-9E-7, above EPS_SCF 1E-7.
Run in the run folder (needs cases/ of the first benchmark). Writes list_def_gw.txt and list_def_rpa.txt."""
import os
import shutil

import make_rpa_inputs as mri

tz = "cc-pVTZ-GTH-HF_k6x6x6"
crystals = ["Si", "C", "SiC", "BN", "AlP", "MgO"]


def read(case):
    return open(f"cases/{case}/input.inp").read()


def write(case, text, source):
    os.makedirs(f"cases/{case}", exist_ok=True)
    open(f"cases/{case}/input.inp", "w").write(text)
    for f in ("BASIS_ccGTH", "POTENTIAL_GTH_HF"):
        if os.path.exists(f"cases/{source}/{f}"):
            shutil.copy(f"cases/{source}/{f}", f"cases/{case}/{f}")


def after_line(text, line, new):
    """Insert the keyword line new after the first line whose stripped content is line, same indent + 2."""
    out, done = [], False
    for x in text.split("\n"):
        out.append(x)
        if not done and x.strip() == line:
            out.append(" " * (len(x) - len(x.lstrip()) + 2) + new)
            done = True
    assert done, line
    return "\n".join(out)


def rpa_regularization(text, reg, tik):
    return after_line(after_line(text, "&RI_RS_RPA", f"REGULARIZATION_RI {reg}"), "&RI_RS", f"TIKHONOV {tik}")


rpa, gw = [], []
# GW: new defaults in the existing case directories, limit 1E-8 in <case>_ref8; LiF aug-TZ2 first (2.7 h per run)
gw_cases = sorted((c for c in os.listdir("cases") if c.startswith("gw_") and "_ref8" not in c),
                  key=lambda c: c != "gw_LiF_aug-TZ2")
for c in gw_cases:
    t = read(c)
    t = after_line(after_line(t, "&GW", "REGULARIZATION_RI 1.0E-8"), "&RI_RS", "TIKHONOV 1.0E-8")
    write(f"{c}_ref8", t, c)
    gw += [f"{c} pr3", f"{c}_ref8 pr3"]

# RPA single points
for x in crystals:
    base = f"rpa_{x}_{tz}"
    t = read(base)
    if x == "SiC":
        t = t.replace("EPS_EIGVAL 1.0E-11", "EPS_EIGVAL 1.0E-7")
        base_new = f"{base}_eigval1e-7"
        write(base_new, t, base)
        rpa += [f"{base_new} master", f"{base_new} pr", f"{base_new} pr3"]
    else:
        base_new = base
        rpa += [f"{base} pr3"]
    write(f"{base_new}_reg1e-6_tik1e-8", rpa_regularization(t, "1.0E-6", "1.0E-8"), base)
    write(f"{base_new}_ref8", rpa_regularization(t, "1.0E-8", "1.0E-8"), base)
    t8 = t.replace("RS_AO_RATIO 14", "RS_AO_RATIO 8")
    write(f"{base_new}_rs8", t8, base)
    write(f"{base_new}_rs8_ref8", rpa_regularization(t8, "1.0E-8", "1.0E-8"), base)
    rpa += [f"{base_new}_reg1e-6_tik1e-8 pr3", f"{base_new}_ref8 pr3", f"{base_new}_ref8 master",
            f"{base_new}_rs8 pr3", f"{base_new}_rs8_ref8 pr3"]

# Si E(a): new defaults in the existing case directories, limit 1E-8
for i in range(9):
    c = f"rpa_Si_{tz}_a{5.31 + 0.03 * i:.2f}"
    write(f"{c}_ref8", rpa_regularization(read(c), "1.0E-8", "1.0E-8"), c)
    rpa += [f"{c} pr3", f"{c}_ref8 pr3"]

# BN E(a), 3.535-3.695 A: current master, smooth inverse alone and new defaults at the old/new default, limit 1E-8
for i in range(9):
    a = 3.535 + 0.02 * i
    c = f"rpa_BN_{tz}_a{a:.3f}"
    mri.write_input("cases", c, "zincblende", "B", "N", a)
    write(c, read(c), f"rpa_BN_{tz}")
    write(f"{c}_ref8", rpa_regularization(read(c), "1.0E-8", "1.0E-8"), f"rpa_BN_{tz}")
    rpa += [f"{c} master", f"{c} pr", f"{c} pr3", f"{c}_ref8 pr3"]

# Si E(a) with cc-pVQZ-GTH-HF, RS_AO_RATIO 8 (production setting), RI_AO_RATIO 3/4/5, new defaults
for ri in (3, 4, 5):
    for i in range(9):
        a = 5.31 + 0.03 * i
        src = f"rpa_Si_{tz}_a{a:.2f}"
        c = f"rpa_Si_cc-pVQZ-GTH-HF_k6x6x6_ri{ri}_a{a:.2f}"
        t = read(src).replace("cc-pVTZ-GTH-HF-q4", "cc-pVQZ-GTH-HF-q4").replace("RS_AO_RATIO 14", "RS_AO_RATIO 8")
        # production QZ setting: the overlap condition number >1E9 of cc-pVQZ-GTH-HF in Si keeps the SCF residual at 0.7-1.5E-6
        t = t.replace("EPS_SCF 1.0E-7", "EPS_SCF 1.0E-5")
        t = t.replace("RI_AO_RATIO 3", f"RI_AO_RATIO {ri}").replace(f"PROJECT {src}", f"PROJECT {c}")
        write(c, t, src)
        rpa += [f"{c} pr3"]

open("list_def_gw.txt", "w").write("".join(f"cases/{x}\n" for x in gw))
open("list_def_rpa.txt", "w").write("".join(f"cases/{x}\n" for x in rpa))
print(len(gw), "GW runs,", len(rpa), "RPA runs")
