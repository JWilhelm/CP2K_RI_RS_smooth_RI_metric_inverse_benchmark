#!/usr/bin/env python3
"""GW100 benchmark of the PR: G0W0@PBE HOMO, LUMO, gap and wall time of every molecule with the current CP2K
master and with the PR (binary pr4), read from cases_gw100/<molecule>/<tag>/output.out and wall.txt. Run in the run
folder; writes gw100_table.txt (all 100 molecules; a missing or failed run is listed with its reason)."""
import os
import re


def read_run(d):
    out = f"{d}/output.out"
    if not os.path.exists(out):
        return None, "no output"
    text = open(out).read()
    if "PROGRAM ENDED" not in text:
        return None, "did not finish"
    values = {}
    for key, pattern in [("homo", r"G0W0 HOMO \(eV\):\s+(\S+)"), ("lumo", r"G0W0 LUMO \(eV\):\s+(\S+)"),
                         ("gap", r"G0W0 HOMO-LUMO gap \(eV\):\s+(\S+)")]:
        m = re.findall(pattern, text)
        if not m:
            return None, f"no {key}"
        values[key] = float(m[-1])
    wall = re.search(r"wall=(\d+) s", open(f"{d}/wall.txt").read())
    values["wall"] = int(wall.group(1))
    return values, ""


molecules = sorted(os.listdir("cases_gw100"), key=lambda m: int(m.split("_")[0]))
lines = [f"{'molecule':14s} {'HOMO master':>12s} {'HOMO PR':>9s} {'LUMO master':>12s} {'LUMO PR':>9s} "
         f"{'gap master':>11s} {'gap PR':>9s} {'dgap meV':>9s} {'t master s':>11s} {'t PR s':>7s}"]
diffs, t_master, t_pr, missing = [], 0, 0, []
for mol in molecules:
    m, why_m = read_run(f"cases_gw100/{mol}/master")
    p, why_p = read_run(f"cases_gw100/{mol}/pr4")
    if m is None or p is None:
        missing.append(f"{mol}: master {why_m or 'ok'}, PR {why_p or 'ok'}")
        lines.append(f"{mol:14s} not compared (master {why_m or 'ok'}, PR {why_p or 'ok'})")
        continue
    d = 1000 * (p["gap"] - m["gap"])
    diffs.append((abs(d), mol, d))
    t_master += m["wall"]
    t_pr += p["wall"]
    lines.append(f"{mol:14s} {m['homo']:12.3f} {p['homo']:9.3f} {m['lumo']:12.3f} {p['lumo']:9.3f} "
                 f"{m['gap']:11.3f} {p['gap']:9.3f} {d:9.0f} {m['wall']:11d} {p['wall']:7d}")
diffs.sort(reverse=True)
n = len(diffs)
summary = [f"compared {n} of {len(molecules)} molecules",
           f"mean |dgap| {sum(x[0] for x in diffs) / n:.1f} meV, max |dgap| {diffs[0][0]:.0f} meV ({diffs[0][1]})",
           f"|dgap| <= 1 meV: {sum(x[0] <= 1 for x in diffs)}, <= 10 meV: {sum(x[0] <= 10 for x in diffs)}, "
           f"> 50 meV: {sum(x[0] > 50 for x in diffs)}",
           f"largest: " + ", ".join(f"{x[1]} {x[2]:+.0f}" for x in diffs[:8]),
           f"wall time sum master {t_master} s, PR {t_pr} s"] + [f"not compared: {x}" for x in missing]
open("gw100_table.txt", "w").write("\n".join(summary + [""] + lines) + "\n")
print("\n".join(summary))
