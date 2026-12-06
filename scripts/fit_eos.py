#!/usr/bin/env python3
"""E(a) of the QZ-RPA RPA runs (cases_qz/rpa_<crystal>_QZ-RPA_k6x6x6_a<a>[_setting]) from results.json: Birch-Murnaghan
fit (cubic polynomial in V^(-2/3)) of the total energy E^DFT - E^xc + E^EXX + E_c^RPA, rms of the fit residual in meV and
the equilibrium lattice constant a0 in Å, for every binary and setting. Usage: fit_eos.py results.json > eos_fits.txt"""
import collections
import json
import re
import sys

import numpy as np

E = collections.defaultdict(dict)
for r in json.load(open(sys.argv[1])):
    m = re.match(r"rpa_(\w+?)_QZ-RPA_k6x6x6_a([\d.]+)_?(\w*)$", r["case"])
    if r["set"] != "cases_qz" or not m or r["e_tot"] is None:
        continue
    E[(m.group(1), m.group(3) or "default", r["binary"])][float(m.group(2))] = float(r["e_tot"])
print(f"{'crystal':8s} {'setting':10s} {'binary':7s} {'points':>6s} {'fit rms meV':>11s} {'a0 A':>8s}")
for (crystal, setting, binary), v in sorted(E.items()):
    a = np.array(sorted(v))
    e = np.array([v[x] for x in a])
    x = (a**3 / 4) ** (-2 / 3)
    c = np.polyfit(x, e, 3)
    rms = np.sqrt(np.mean((e - np.polyval(c, x)) ** 2)) * 27211.386
    xs = np.linspace(x.min(), x.max(), 200001)
    i = np.polyval(c, xs).argmin()
    a0 = (4 * xs[i] ** -1.5) ** (1 / 3)
    edge = " (minimum at the edge of the scan)" if i in (0, len(xs) - 1) else ""
    print(f"{crystal:8s} {setting:10s} {binary:7s} {len(a):6d} {rms:11.2f} {a0:8.4f}{edge}")
