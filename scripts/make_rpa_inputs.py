#!/usr/bin/env python3
"""RPA inputs for the benchmark (smooth regularised inverse of the RI metric): RI_RS_RPA single points of
Si, C, SiC, BN, AlP (zinc blende) and MgO (rock salt), primitive fcc cell at the experimental lattice constant,
GTH-HF pseudopotentials with cc-pVTZ-GTH-HF, shifted Monkhorst-Pack 6x6x6, AUTO_RI RI_AO_RATIO 3, RS_AO_RATIO 14,
all other RI-RS parameters (REGULARIZATION_RI, TIKHONOV, grid optimisation) at their defaults.
Si additionally at nine lattice constants 5.31-5.55 A (E(a) scan). Usage: make_rpa_inputs.py <output directory>"""
import os
import sys

crystals = {
    "Si": ("zincblende", ("Si", "Si"), 5.431),
    "C": ("zincblende", ("C", "C"), 3.567),
    "SiC": ("zincblende", ("Si", "C"), 4.358),
    "BN": ("zincblende", ("B", "N"), 3.615),
    "AlP": ("zincblende", ("Al", "P"), 5.463),
    "MgO": ("rocksalt", ("Mg", "O"), 4.212),
}
valence = {"B": 3, "C": 4, "N": 5, "O": 6, "Mg": 10, "Al": 3, "Si": 4, "P": 5}

template = """&GLOBAL
  PROJECT {project}
  PRINT_LEVEL MEDIUM
  RUN_TYPE ENERGY
&END GLOBAL
&FORCE_EVAL
  &DFT
    BASIS_SET_FILE_NAME BASIS_ccGTH
    POTENTIAL_FILE_NAME POTENTIAL_GTH_HF
    SORT_BASIS EXP
    &KPOINTS
      SCHEME MONKHORST-PACK 6 6 6
      PARALLEL_GROUP_SIZE -1
    &END KPOINTS
    &MGRID
      CUTOFF 1000
      REL_CUTOFF 60
    &END MGRID
    &QS
      EPS_DEFAULT 1.0E-24
    &END QS
    &SCF
      ADDED_MOS -1
      EPS_EIGVAL 1.0E-11
      CHOLESKY OFF
      EPS_SCF 1.0E-7
      MAX_SCF 200
      &MIXING
        METHOD BROYDEN_MIXING
        ALPHA 0.2
        BETA 0.5
        NBROYDEN 8
      &END MIXING
    &END SCF
    &XC
      &XC_FUNCTIONAL PBE
      &END XC_FUNCTIONAL
      &WF_CORRELATION
        &RI_RS_RPA
          &AUTO_RI
            RI_AO_RATIO 3
          &END AUTO_RI
          &RI_RS
            &GRID_OPTIMIZATION
              RS_AO_RATIO 14
            &END GRID_OPTIMIZATION
          &END RI_RS
        &END RI_RS_RPA
      &END WF_CORRELATION
    &END XC
  &END DFT
  &SUBSYS
    &CELL
      A {zero:14.8f} {h:14.8f} {h:14.8f}
      B {h:14.8f} {zero:14.8f} {h:14.8f}
      C {h:14.8f} {h:14.8f} {zero:14.8f}
      CANONICALIZE F
    &END CELL
    &COORD
      {e1:<4s} {zero:14.8f} {zero:14.8f} {zero:14.8f}
      {e2:<4s} {s:14.8f} {s:14.8f} {s:14.8f}
    &END COORD
{kinds}  &END SUBSYS
&END FORCE_EVAL
"""


def write_input(out_dir, project, structure, e1, e2, a):
    kinds = "".join(f"    &KIND {e}\n      BASIS_SET cc-pVTZ-GTH-HF-q{valence[e]}\n"
                    f"      POTENTIAL GTH-HF-q{valence[e]}\n    &END KIND\n" for e in dict.fromkeys((e1, e2)))
    shift = a / 4 if structure == "zincblende" else a / 2
    os.makedirs(f"{out_dir}/{project}", exist_ok=True)
    with open(f"{out_dir}/{project}/input.inp", "w") as f:
        f.write(template.format(project=project, h=a / 2, zero=0.0, s=shift, e1=e1, e2=e2, kinds=kinds))
    print(project)


if __name__ == "__main__":
    out_dir = sys.argv[1]
    for name, (structure, (e1, e2), a) in crystals.items():
        write_input(out_dir, f"rpa_{name}_cc-pVTZ-GTH-HF_k6x6x6", structure, e1, e2, a)
    for i in range(9):
        a = 5.31 + 0.03 * i
        write_input(out_dir, f"rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a{a:.2f}", "zincblende", "Si", "Si", a)
