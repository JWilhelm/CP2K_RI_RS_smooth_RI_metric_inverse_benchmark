#!/usr/bin/env python3
"""RPA inputs of the benchmark with the QZ-RPA basis (BASIS_QZ_RPA_ALL_b0.10_v5_5dec2026, md5 831ab7c4) and the
GTH-HF-REV pseudopotentials (POTENTIAL_GTH_HF_REV of 0190, md5 153e7114; Al small core q11-rev2, Mg q10).
Si, C, SiC, BN, AlP (zinc blende), MgO (rock salt), primitive cell at the experimental lattice constant, shifted
Monkhorst-Pack 6x6x6, AUTO_RI RI_AO_RATIO 3, RS_AO_RATIO 8 (production setting).
Settings per crystal (case suffix, builds):
  (none)             master (REGULARIZATION_RI/TIKHONOV default 1E-4), pr (smooth inverse at 1E-4), pr3 (smooth inverse + new defaults 1E-6)
  _reg6              master with REGULARIZATION_RI = TIKHONOV = 1E-6 (new defaults without the smooth inverse)
  _ref8              REGULARIZATION_RI = TIKHONOV = 1E-8: master, pr3
  _reg1e-6_tik1e-8   pr3
  _rs14, _rs14_ref8  RS_AO_RATIO 14 at the new defaults and at 1E-8: pr3
E(a): Si 5.31-5.55 A and BN 3.535-3.695 A (9 points each): master, pr, pr3, pr3 at 1E-8; Si also RI_AO_RATIO 4 and 5 (pr3).
Run in the run folder; needs BASIS_QZ_RPA_ALL_b0.10_v5_5dec2026 and POTENTIAL_GTH_HF_REV there.
Writes cases_qz/<case>/input.inp and list_qz_1.txt, list_qz_2.txt (two halves of similar cost)."""
import os
import shutil

basis_file = "BASIS_QZ_RPA_ALL_b0.10_v5_5dec2026"
potential_file = "POTENTIAL_GTH_HF_REV"
crystals = {
    "Si": ("zincblende", ("Si", "Si"), 5.431),
    "C": ("zincblende", ("C", "C"), 3.567),
    "SiC": ("zincblende", ("Si", "C"), 4.358),
    "BN": ("zincblende", ("B", "N"), 3.615),
    "AlP": ("zincblende", ("Al", "P"), 5.463),
    "MgO": ("rocksalt", ("Mg", "O"), 4.212),
}
potential = {"B": "GTH-HF-REV-q3", "C": "GTH-HF-REV-q4", "N": "GTH-HF-REV-q5", "O": "GTH-HF-REV-q6",
             "Mg": "GTH-HF-REV-q10", "Al": "GTH-HF-REV-q11-rev2", "Si": "GTH-HF-REV-q4", "P": "GTH-HF-REV-q5"}

template = """&GLOBAL
  PROJECT {project}
  PRINT_LEVEL MEDIUM
  RUN_TYPE ENERGY
&END GLOBAL
&FORCE_EVAL
  &DFT
    BASIS_SET_FILE_NAME {basis_file}
    POTENTIAL_FILE_NAME {potential_file}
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
      MAX_SCF 400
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
{regularization_ri}          &AUTO_RI
            RI_AO_RATIO {ri}
          &END AUTO_RI
          &RI_RS
{tikhonov}            &GRID_OPTIMIZATION
              RS_AO_RATIO {rs}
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


def write_input(case, structure, e1, e2, a, ri=3, rs=8, reg=None, tik=None):
    kinds = "".join(f"    &KIND {e}\n      BASIS_SET QZ-RPA\n      POTENTIAL {potential[e]}\n    &END KIND\n"
                    for e in dict.fromkeys((e1, e2)))
    shift = a / 4 if structure == "zincblende" else a / 2
    os.makedirs(f"cases_qz/{case}", exist_ok=True)
    with open(f"cases_qz/{case}/input.inp", "w") as f:
        f.write(template.format(
            project=case, basis_file=basis_file, potential_file=potential_file, ri=ri, rs=rs, h=a / 2, zero=0.0,
            s=shift, e1=e1, e2=e2, kinds=kinds,
            regularization_ri=f"          REGULARIZATION_RI {reg}\n" if reg else "",
            tikhonov=f"            TIKHONOV {tik}\n" if tik else ""))
    for f in (basis_file, potential_file):
        shutil.copy(f, f"cases_qz/{case}/{f}")


runs = []
for name, (structure, (e1, e2), a) in crystals.items():
    c = f"rpa_{name}_QZ-RPA_k6x6x6"
    write_input(c, structure, e1, e2, a)
    write_input(f"{c}_reg6", structure, e1, e2, a, reg="1.0E-6", tik="1.0E-6")
    write_input(f"{c}_ref8", structure, e1, e2, a, reg="1.0E-8", tik="1.0E-8")
    write_input(f"{c}_reg1e-6_tik1e-8", structure, e1, e2, a, reg="1.0E-6", tik="1.0E-8")
    write_input(f"{c}_rs14", structure, e1, e2, a, rs=14)
    write_input(f"{c}_rs14_ref8", structure, e1, e2, a, rs=14, reg="1.0E-8", tik="1.0E-8")
    runs += [f"{c} master", f"{c} pr", f"{c} pr3", f"{c}_reg6 master", f"{c}_ref8 master", f"{c}_ref8 pr3",
             f"{c}_reg1e-6_tik1e-8 pr3", f"{c}_rs14 pr3", f"{c}_rs14_ref8 pr3"]

for name, a_list in (("Si", [5.31 + 0.03 * i for i in range(9)]), ("BN", [3.535 + 0.02 * i for i in range(9)])):
    structure, (e1, e2), _ = crystals[name]
    for a in a_list:
        c = f"rpa_{name}_QZ-RPA_k6x6x6_a{a:.3f}"
        write_input(c, structure, e1, e2, a)
        write_input(f"{c}_ref8", structure, e1, e2, a, reg="1.0E-8", tik="1.0E-8")
        runs += [f"{c} master", f"{c} pr", f"{c} pr3", f"{c}_ref8 pr3"]
        if name == "Si":
            for ri in (4, 5):
                write_input(f"{c}_ri{ri}", structure, e1, e2, a, ri=ri)
                runs += [f"{c}_ri{ri} pr3"]

open("list_qz_1.txt", "w").write("".join(f"cases_qz/{x}\n" for x in runs[0::2]))
open("list_qz_2.txt", "w").write("".join(f"cases_qz/{x}\n" for x in runs[1::2]))
print(len(runs), "RPA runs")
