#!/usr/bin/env python3
"""Collect the benchmark results (current CP2K master vs PR) of all cases/<case>/<build>/output.out and
cases_qz/<case>/<build>/output.out (QZ-RPA RPA runs) into
results.json: RPA E^EXX, E_c^RPA and total energy (Ha), G0W0 and G0W0+SOC band edges and gaps (eV), AUTO_RI counts,
wall time and the CP2K timing lines of the expensive routines. Usage: collect.py <run folder>"""
import glob
import json
import os
import re
import sys

keys = {
    "e_exx": r"RI-RS-RPA\| Exact exchange energy E\^EXX:\s+(\S+)",
    "e_c": r"RI-RS-RPA\| RPA correlation energy E_c\^RPA:\s+(\S+)",
    "e_tot": r"RI-RS-RPA\| Total energy E\^DFT-E\^xc\+E\^EXX\+E_c\^RPA:\s+(\S+)",
    "gw_vbm": r"^ G0W0 valence band maximum \(eV\):\s+(\S+)",
    "gw_cbm": r"^ G0W0 conduction band minimum \(eV\):\s+(\S+)",
    "gw_ind": r"^ G0W0 indirect band gap \(eV\):\s+(\S+)",
    "gw_dir": r"^ G0W0 direct band gap \(eV\):\s+(\S+)",
    "gwsoc_ind": r"^ G0W0\+SOC indirect band gap \(eV\):\s+(\S+)",
    "scf_ind": r"^ SCF indirect band gap \(eV\):\s+(\S+)",
    "n_ri": r"Number of automatic RI functions\s+(\d+)",
    "cp2k_time": r"^ CP2K\s+1\s+\S+\s+\S+\s+\S+\s+\S+\s+(\S+)",
}
run_dir = sys.argv[1]
out = []
for f in sorted(glob.glob(f"{run_dir}/cases/*/*/output.out") + glob.glob(f"{run_dir}/cases_qz/*/*/output.out")):
    case, tag = f.split("/")[-3:-1]
    text = open(f, errors="replace").read()
    rec = {"case": case, "binary": tag, "set": f.split("/")[-4], "ended": "PROGRAM ENDED" in text}
    for k, p in keys.items():
        m = re.findall(p, text, re.M)
        rec[k] = m[-1] if m else None
    rec["warnings"] = sorted(set(re.findall(r"\*\*\* WARNING in (\S+)", text)))
    timings = {}
    for routine in ("compute_metric_coulomb_factor", "regularized_metric_inverse", "local_complex_power",
                    "gamma_metric_factor_distributed", "compute_chi", "compute_W0", "rpa_calc_ri_rs_small_cell_full_kp"):
        m = re.findall(rf"^ {routine}\s+\d+\s+\S+\s+\S+\s+\S+\s+\S+\s+(\S+)", text, re.M)
        if m:
            timings[routine] = float(m[-1])
    rec["timings"] = timings
    w = os.path.join(os.path.dirname(f), "wall.txt")
    if os.path.exists(w):
        last = open(w).read().strip().split("\n")[-1]
        rec["wall"] = int(re.search(r"wall=(\d+)", last).group(1))
        rec["node"] = re.search(r"node=(\S+)", last).group(1)
    out.append(rec)
json.dump(out, open(f"{run_dir}/results.json", "w"), indent=1)
for r in out:
    print(r["case"], r["binary"], r["ended"], r["e_exx"], r["e_c"], r["gw_ind"], r["gwsoc_ind"], r.get("wall"))
