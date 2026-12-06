#!/usr/bin/env python3
"""Tables of all test cases of the benchmark (smooth regularized inverse of the RI metric) from results.json
(collect.py) and gw100_table.txt (collect_gw100.py). Usage: make_tables.py <folder with results.json> > tables.md
Binaries: master = current CP2K master ac741e6bd2; pr = PR with the old default 1E-4; pr3 = PR with the defaults of the
PR (REGULARIZATION_RI = TIKHONOV = 1E-6 for periodic RI-RS RPA, 1E-4 kept for k-point GW); pr4 = final PR code."""
import collections
import json
import sys

folder = sys.argv[1]
runs = json.load(open(f"{folder}/results.json"))
HA_MEV = 27211.386

by_case = collections.defaultdict(dict)
for r in runs:
    by_case[(r["set"], r["case"])][r["binary"]] = r


def fmt(x, f):
    return "" if x is None else format(float(x), f)


print("## Periodic RI-RS RPA, QZ-RPA basis, GTH-HF-REV pseudopotentials, 6x6x6 (cases_qz)\n")
print("E^EXX and E_c^RPA in Ha, wall time in s on one Noctua 2 node. Case suffix: none = default of the binary, "
      "_reg6 = REGULARIZATION_RI = TIKHONOV = 1E-6, _ref8 = both 1E-8, _reg1e-6_tik1e-8, _rs14 = RS_AO_RATIO 14, "
      "_a<x> = lattice constant x in Å.\n")
print("| case | binary | E^EXX | E_c^RPA | wall |\n|---|---|---|---|---|")
for (s, c), b in sorted(by_case.items()):
    if s != "cases_qz":
        continue
    for name in sorted(b):
        r = b[name]
        status = "" if r["ended"] else " (did not finish)"
        print(f"| {c}{status} | {name} | {fmt(r['e_exx'], '.6f')} | {fmt(r['e_c'], '.6f')} | {r.get('wall', '')} |")

print("\n## Periodic RI-RS G0W0@PBE with k-points (cases, gw_*)\n")
print("Indirect G0W0 and G0W0+SOC gaps in eV, wall time in s. _ref8 = REGULARIZATION_RI = TIKHONOV = 1E-8.\n")
print("| case | binary | G0W0 gap | G0W0+SOC gap | wall |\n|---|---|---|---|---|")
for (s, c), b in sorted(by_case.items()):
    if s != "cases" or not c.startswith("gw_"):
        continue
    for name in sorted(b):
        r = b[name]
        status = "" if r["ended"] else " (did not finish)"
        print(f"| {c}{status} | {name} | {fmt(r['gw_ind'], '.3f')} | {fmt(r['gwsoc_ind'], '.3f')} | {r.get('wall', '')} |")

print("\n## Periodic RI-RS RPA, cc-pVTZ-GTH-HF, 6x6x6 (cases, rpa_*; first set, before the switch to QZ-RPA)\n")
print("| case | binary | E^EXX | E_c^RPA | wall |\n|---|---|---|---|---|")
for (s, c), b in sorted(by_case.items()):
    if s != "cases" or not c.startswith("rpa_"):
        continue
    for name in sorted(b):
        r = b[name]
        status = "" if r["ended"] else " (did not finish)"
        print(f"| {c}{status} | {name} | {fmt(r['e_exx'], '.6f')} | {fmt(r['e_c'], '.6f')} | {r.get('wall', '')} |")

other = sorted(c for (s, c) in by_case if s == "cases" and not c.startswith(("gw_", "rpa_")))
if other:
    print("\n## Other runs (SCF diagnostics of SiC, PBE only)\n")
    print(", ".join(other))

print("\n## Molecular RI-RS G0W0@PBE, GW100, AUTO_RI, aug-SZV-MOLOPT-GTH-tier-2 (cases_gw100)\n")
print("```")
print(open(f"{folder}/gw100_table.txt").read().rstrip())
print("```")
