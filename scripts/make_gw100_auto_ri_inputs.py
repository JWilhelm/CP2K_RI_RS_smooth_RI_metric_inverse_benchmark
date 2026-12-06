#!/usr/bin/env python3
"""Molecular RI-RS G0W0@PBE inputs of all 100 GW100 molecules with AUTO_RI, aug-SZV-MOLOPT-GTH-tier-2, for the
benchmark: the PR changes the inverse of the AUTO_RI fitting metric of molecules from a hard eigenvalue cut
(1E-6 times the largest eigenvalue) to the smooth regularized inverse. Geometries are the &COORD blocks of the GW100
inputs in 53_benchmark_RI_opt/129_GW100_Si293_AO_frontier_optimization_coopfst/runs/gw100/<molecule>/szv_t1/input.inp.
GW settings as in 53_benchmark_RI_opt/144_Figure1_complete_initial_metdyn (30 time/frequency points, AUTO_RI
RI_AO_RATIO 4, RS_AO_RATIO 7). Run on Noctua in the run folder; writes cases_gw100/<molecule>/input.inp and
list_gw100.txt (every molecule with the binaries master and pr4)."""
import os
import re

src = "/scratch/hpc-prf-metdyn/eprop2d1_Jan/53_benchmark_RI_opt/129_GW100_Si293_AO_frontier_optimization_coopfst"
basis_file = "/scratch/hpc-prf-metdyn/eprop2d1_Jan/53_benchmark_RI_opt/144_Figure1_complete_initial_metdyn/assets/" \
             "BASIS_GTH_MOLOPT_AUG_for_excited_states.fixed"
potential_file = f"{src}/assets/GTH_POTENTIALS"
basis = "aug-SZV-MOLOPT-GTH-tier-2"

template = """&GLOBAL
  PRINT_LEVEL MEDIUM
  RUN_TYPE ENERGY
  PROJECT {name}
&END GLOBAL
&FORCE_EVAL
  METHOD QUICKSTEP
  &DFT
    BASIS_SET_FILE_NAME {basis_file}
    POTENTIAL_FILE_NAME {potential_file}
    &MGRID
      CUTOFF 600
      NGRIDS 5
      REL_CUTOFF 60
    &END MGRID
    &POISSON
      PERIODIC NONE
      POISSON_SOLVER MULTIPOLE
    &END POISSON
    &QS
      METHOD GPW
      EPS_DEFAULT 1.0E-12
      EPS_PGF_ORB 1.0E-12
    &END QS
    &SCF
      ADDED_MOS -1
      EPS_SCF 1.0E-7
      MAX_SCF 200
      SCF_GUESS ATOMIC
      &MIXING
        METHOD BROYDEN_MIXING
        ALPHA 0.2
        NBROYDEN 8
      &END MIXING
    &END SCF
    &XC
      &XC_FUNCTIONAL PBE
      &END XC_FUNCTIONAL
    &END XC
  &END DFT
  &PROPERTIES
    &BANDSTRUCTURE
      &GW
        NUM_TIME_FREQ_POINTS 30
        EPS_FILTER 1.0E-7
        &AUTO_RI
          RI_AO_RATIO 4
        &END AUTO_RI
        &RI_RS
          &GRID_OPTIMIZATION
            RS_AO_RATIO 7
          &END GRID_OPTIMIZATION
        &END RI_RS
        &PRINT
          &RESTART OFF
          &END RESTART
        &END PRINT
      &END GW
    &END BANDSTRUCTURE
  &END PROPERTIES
  &SUBSYS
    &CELL
      ABC 20 20 20
      PERIODIC NONE
    &END CELL
{coord}{kinds}    &TOPOLOGY
      &CENTER_COORDINATES
      &END CENTER_COORDINATES
    &END TOPOLOGY
  &END SUBSYS
&END FORCE_EVAL
"""

available = set(re.findall(r"^\s*([A-Z][a-z]?)\s+" + re.escape(basis) + r"\s*$", open(basis_file).read(), re.M))
molecules = sorted(os.listdir(f"{src}/runs/gw100"), key=lambda m: int(m.split("_")[0]))
runs = []
for mol in molecules:
    text = open(f"{src}/runs/gw100/{mol}/szv_t1/input.inp").read()
    coord = re.search(r"^ *&COORD\n.*?^ *&END COORD\n", text, re.S | re.M).group(0)
    elements = list(dict.fromkeys(line.split()[0] for line in coord.splitlines()[1:-1]))
    missing = [e for e in elements if e not in available]
    if missing:
        raise SystemExit(f"{mol}: no {basis} for {missing}")
    kinds = "".join(f"    &KIND {e}\n      BASIS_SET {basis}\n      POTENTIAL GTH-PBE\n    &END KIND\n" for e in elements)
    os.makedirs(f"cases_gw100/{mol}", exist_ok=True)
    with open(f"cases_gw100/{mol}/input.inp", "w") as f:
        f.write(template.format(name=f"gw100_{mol}", basis_file=basis_file, potential_file=potential_file,
                                coord=coord, kinds=kinds))
    runs += [f"cases_gw100/{mol} master", f"cases_gw100/{mol} pr4"]

open("list_gw100.txt", "w").write("".join(f"{r}\n" for r in runs))
print(len(molecules), "molecules,", len(runs), "runs")
