# CP2K RI-RS: smooth regularized inverse of the RI metric — benchmark

Benchmark for the CP2K pull request that replaces the hard eigenvalue cut of the RI metric inverse in the RI-RS GW and
RPA code by a smooth regularized inverse, and sets REGULARIZATION_RI = TIKHONOV = 1E-6 as defaults for periodic
RI-RS RPA with k-points (k-point RI-RS GW keeps 1E-4).

- current CP2K master (ac741e6bd2): inverse metric M⁻¹ = Σ_i u_i u_iᵀ / m_i over the eigenvalues m_i ≥ ε m_max,
  all others dropped; ε = REGULARIZATION_RI, default 1E-4 for periodic RI-RS.
- PR: M⁺ = Σ_i u_i u_iᵀ m_i / (m_i² + μ²) with μ = ε Tr(M)/n for all eigenvalues; same in the AUTO_RI metric
  of molecules and in the Γ-point correction of large cells.

## Binaries (folder names under every case)

| folder | code | REGULARIZATION_RI / TIKHONOV default, periodic RPA | k-point GW |
|---|---|---|---|
| master | current CP2K master ac741e6bd2, hard cut | 1E-4 / 1E-4 | 1E-4 / 1E-4 |
| pr | smooth inverse, old defaults | 1E-4 / 1E-4 | 1E-4 / 1E-4 |
| pr3 | smooth inverse, 1E-6 also for GW (not the final PR; shows why GW keeps 1E-4) | 1E-6 / 1E-6 | 1E-6 / 1E-6 |
| pr4 | final PR | 1E-6 / 1E-6 | 1E-4 / 1E-4 |

pr4 and pr3 have the same RPA code; pr4 and pr have the same GW code. Settings that differ from the defaults are given
by the case-name suffix (`_reg6` = 1E-6 for both, `_ref8` = 1E-8 for both, `_reg1e-6_tik1e-8`, `_rs14` = RS_AO_RATIO 14,
`_a<x>` = lattice constant x in Å).

## Test sets

- `cases_qz/`: periodic RI-RS RPA, QZ-RPA basis (`BASIS_QZ_RPA_ALL_b0.10_v5_5dec2026`), GTH-HF-REV pseudopotentials
  (`POTENTIAL_GTH_HF_REV`), Si, C, SiC, BN, AlP, MgO at the experimental lattice constant, 6x6x6, AUTO_RI RI_AO_RATIO 3,
  RS_AO_RATIO 8; E(a) of Si and BN (9 lattice constants). Fits of E(a): `eos_fits.txt`.
- `cases/gw_*`: periodic RI-RS G0W0@PBE with k-points, 13 crystals and the monolayers MoS₂ and WSe₂, 19 crystal/basis combinations (case suffix aug-SZ2 = aug-SZV-MOLOPT-GTH-tier-2, aug-TZ2 = aug-TZVP-MOLOPT-GTH-tier-2).
- `cases/rpa_*`: first RPA set with cc-pVTZ-GTH-HF (6 crystals, Si E(a)), before the switch to the QZ-RPA basis.
- `cases_gw100/`: molecular RI-RS G0W0@PBE of all 100 GW100 molecules, AUTO_RI, aug-SZV-MOLOPT-GTH-tier-2, master and pr4.
- `cases/diag_*`: PBE SCF checks of SiC (overlap condition number 1E9).

Every run: `input.inp`, `output.out`, `wall.txt` (wall time on one Noctua 2 node, 16 MPI x 8 threads). Run lists
`list_*.txt`, scripts in `scripts/` (input generators, `run_farm.sbatch`, `collect.py` → `results.json`,
`collect_gw100.py` → `gw100_table.txt`, `fit_eos.py` → `eos_fits.txt`, `make_tables.py` → tables below).

## Runs without a result

- `cases/rpa_SiC_cc-pVTZ-GTH-HF_k6x6x6_reg1e-6/master`, `..._reg1e-8/pr`: SCF not converged (overlap condition number
  1.1E9, SCF residual floor 1E-7 to 9E-7 with EPS_EIGVAL 1E-11); repeated with EPS_EIGVAL 1E-7 in the `_eigval1e-7` cases.
- `cases/rpa_Si_cc-pVQZ-GTH-HF_k6x6x6_ri3_a5.34/pr3`, `..._ri4_a5.34/pr3`, `..._ri4_a5.37/pr3`: stopped by hand when the
  RPA set was moved from cc-pVQZ-GTH-HF to the QZ-RPA basis (`cases_qz`).

## Tables of all test cases

## Periodic RI-RS RPA, QZ-RPA basis, GTH-HF-REV pseudopotentials, 6x6x6 (cases_qz)

E^EXX and E_c^RPA in Ha, wall time in s on one Noctua 2 node. Case suffix: none = default of the binary, _reg6 = REGULARIZATION_RI = TIKHONOV = 1E-6, _ref8 = both 1E-8, _reg1e-6_tik1e-8, _rs14 = RS_AO_RATIO 14, _a<x> = lattice constant x in Å.

| case | binary | E^EXX | E_c^RPA | wall |
|---|---|---|---|---|
| rpa_AlP_QZ-RPA_k6x6x6 | master | -10.924430 | -0.772391 | 521 |
| rpa_AlP_QZ-RPA_k6x6x6 | pr | -11.146862 | -0.853023 | 523 |
| rpa_AlP_QZ-RPA_k6x6x6 | pr3 | -11.160093 | -0.876261 | 523 |
| rpa_AlP_QZ-RPA_k6x6x6_ref8 | master | -11.160167 | -0.877232 | 522 |
| rpa_AlP_QZ-RPA_k6x6x6_ref8 | pr3 | -11.160174 | -0.877281 | 523 |
| rpa_AlP_QZ-RPA_k6x6x6_reg1e-6_tik1e-8 | pr3 | -11.160114 | -0.876268 | 521 |
| rpa_AlP_QZ-RPA_k6x6x6_reg6 | master | -11.157937 | -0.865891 | 521 |
| rpa_AlP_QZ-RPA_k6x6x6_rs14 | pr3 | -11.160108 | -0.877351 | 910 |
| rpa_AlP_QZ-RPA_k6x6x6_rs14_ref8 | pr3 | -8.046083 | -76.241168 | 908 |
| rpa_BN_QZ-RPA_k6x6x6 | master | -3.383263 | -0.484974 | 1047 |
| rpa_BN_QZ-RPA_k6x6x6 | pr | -3.384576 | -0.490683 | 1022 |
| rpa_BN_QZ-RPA_k6x6x6 | pr3 | -3.384764 | -0.491752 | 1025 |
| rpa_BN_QZ-RPA_k6x6x6_a3.535 | master | -3.434862 | -0.483323 | 1144 |
| rpa_BN_QZ-RPA_k6x6x6_a3.535 | pr | -3.435782 | -0.489165 | 1146 |
| rpa_BN_QZ-RPA_k6x6x6_a3.535 | pr3 | -3.435971 | -0.490646 | 1136 |
| rpa_BN_QZ-RPA_k6x6x6_a3.535_ref8 | pr3 | -3.435396 | -0.502441 | 1141 |
| rpa_BN_QZ-RPA_k6x6x6_a3.555 | master | -3.421765 | -0.483716 | 1101 |
| rpa_BN_QZ-RPA_k6x6x6_a3.555 | pr | -3.422756 | -0.489529 | 1101 |
| rpa_BN_QZ-RPA_k6x6x6_a3.555 | pr3 | -3.422947 | -0.490950 | 1098 |
| rpa_BN_QZ-RPA_k6x6x6_a3.555_ref8 | pr3 | -3.428714 | -0.511442 | 1103 |
| rpa_BN_QZ-RPA_k6x6x6_a3.575 | master | -3.408606 | -0.483861 | 1059 |
| rpa_BN_QZ-RPA_k6x6x6_a3.575 | pr | -3.409859 | -0.489923 | 1057 |
| rpa_BN_QZ-RPA_k6x6x6_a3.575 | pr3 | -3.410050 | -0.491283 | 1059 |
| rpa_BN_QZ-RPA_k6x6x6_a3.575_ref8 | pr3 | -3.411363 | -0.507360 | 1053 |
| rpa_BN_QZ-RPA_k6x6x6_a3.595 | master | -3.395948 | -0.484352 | 1026 |
| rpa_BN_QZ-RPA_k6x6x6_a3.595 | pr | -3.397144 | -0.490314 | 1030 |
| rpa_BN_QZ-RPA_k6x6x6_a3.595 | pr3 | -3.397274 | -0.491593 | 1023 |
| rpa_BN_QZ-RPA_k6x6x6_a3.595_ref8 | pr3 | -3.410340 | -1.116196 | 1029 |
| rpa_BN_QZ-RPA_k6x6x6_a3.615 | master | -3.383263 | -0.484974 | 994 |
| rpa_BN_QZ-RPA_k6x6x6_a3.615 | pr | -3.384576 | -0.490683 | 995 |
| rpa_BN_QZ-RPA_k6x6x6_a3.615 | pr3 | -3.384763 | -0.491756 | 995 |
| rpa_BN_QZ-RPA_k6x6x6_a3.615_ref8 | pr3 | -3.385844 | -0.511734 | 995 |
| rpa_BN_QZ-RPA_k6x6x6_a3.635 | master | -3.370966 | -0.485687 | 963 |
| rpa_BN_QZ-RPA_k6x6x6_a3.635 | pr | -3.372125 | -0.490907 | 961 |
| rpa_BN_QZ-RPA_k6x6x6_a3.635 | pr3 | -3.372264 | -0.492494 | 958 |
| rpa_BN_QZ-RPA_k6x6x6_a3.635_ref8 | pr3 | -3.366962 | -0.513598 | 956 |
| rpa_BN_QZ-RPA_k6x6x6_a3.655 | master | -3.358485 | -0.486002 | 935 |
| rpa_BN_QZ-RPA_k6x6x6_a3.655 | pr | -3.359826 | -0.491320 | 934 |
| rpa_BN_QZ-RPA_k6x6x6_a3.655 | pr3 | -3.360006 | -0.492718 | 931 |
| rpa_BN_QZ-RPA_k6x6x6_a3.655_ref8 | pr3 | -3.360210 | -0.512786 | 934 |
| rpa_BN_QZ-RPA_k6x6x6_a3.675 | master | -3.346448 | -0.486487 | 907 |
| rpa_BN_QZ-RPA_k6x6x6_a3.675 | pr | -3.347670 | -0.491698 | 903 |
| rpa_BN_QZ-RPA_k6x6x6_a3.675 | pr3 | -3.347864 | -0.493154 | 899 |
| rpa_BN_QZ-RPA_k6x6x6_a3.675_ref8 | pr3 | -3.348250 | -0.516778 | 902 |
| rpa_BN_QZ-RPA_k6x6x6_a3.695 | master | -3.334446 | -0.487025 | 876 |
| rpa_BN_QZ-RPA_k6x6x6_a3.695 | pr | -3.335645 | -0.492075 | 879 |
| rpa_BN_QZ-RPA_k6x6x6_a3.695 | pr3 | -3.335841 | -0.493588 | 868 |
| rpa_BN_QZ-RPA_k6x6x6_a3.695_ref8 | pr3 | -3.338187 | -0.856416 | 873 |
| rpa_BN_QZ-RPA_k6x6x6_ref8 | master | -3.384872 | -0.492009 | 1024 |
| rpa_BN_QZ-RPA_k6x6x6_ref8 | pr3 | -3.385539 | -0.509925 | 1023 |
| rpa_BN_QZ-RPA_k6x6x6_reg1e-6_tik1e-8 | pr3 | -3.384726 | -0.491907 | 1020 |
| rpa_BN_QZ-RPA_k6x6x6_reg6 | master | -3.384683 | -0.491365 | 1025 |
| rpa_BN_QZ-RPA_k6x6x6_rs14 | pr3 | -3.385305 | -0.492059 | 1434 |
| rpa_BN_QZ-RPA_k6x6x6_rs14_ref8 | pr3 | -2.614180 | -381.915744 | 1486 |
| rpa_C_QZ-RPA_k6x6x6 | master | -3.198386 | -0.497941 | 752 |
| rpa_C_QZ-RPA_k6x6x6 | pr | -3.199254 | -0.502575 | 752 |
| rpa_C_QZ-RPA_k6x6x6 | pr3 | -3.199349 | -0.503330 | 752 |
| rpa_C_QZ-RPA_k6x6x6_ref8 | master | -3.198514 | -0.506138 | 773 |
| rpa_C_QZ-RPA_k6x6x6_ref8 | pr3 | -3.153623 | -3.656130 | 754 |
| rpa_C_QZ-RPA_k6x6x6_reg1e-6_tik1e-8 | pr3 | -3.199050 | -0.503829 | 756 |
| rpa_C_QZ-RPA_k6x6x6_reg6 | master | -3.199336 | -0.502991 | 751 |
| rpa_C_QZ-RPA_k6x6x6_rs14 | pr3 | -3.198958 | -0.503599 | 1044 |
| rpa_C_QZ-RPA_k6x6x6_rs14_ref8 | pr3 | 7.421303 | -81.716947 | 1024 |
| rpa_MgO_QZ-RPA_k6x6x6 | master | -11.630419 | -0.889161 | 1395 |
| rpa_MgO_QZ-RPA_k6x6x6 | pr | -11.638694 | -0.930659 | 1400 |
| rpa_MgO_QZ-RPA_k6x6x6 | pr3 | -11.639738 | -0.938537 | 1370 |
| rpa_MgO_QZ-RPA_k6x6x6_ref8 | master | -11.639705 | -0.938588 | 1397 |
| rpa_MgO_QZ-RPA_k6x6x6_ref8 | pr3 | -11.639707 | -0.938594 | 1402 |
| rpa_MgO_QZ-RPA_k6x6x6_reg1e-6_tik1e-8 | pr3 | -11.639703 | -0.938545 | 1434 |
| rpa_MgO_QZ-RPA_k6x6x6_reg6 | master | -11.639601 | -0.936414 | 1398 |
| rpa_MgO_QZ-RPA_k6x6x6_rs14 | pr3 | -11.639802 | -0.939192 | 1858 |
| rpa_MgO_QZ-RPA_k6x6x6_rs14_ref8 | pr3 | -11.659046 | -3.182291 | 1593 |
| rpa_SiC_QZ-RPA_k6x6x6 | master | -2.731320 | -0.451783 | 518 |
| rpa_SiC_QZ-RPA_k6x6x6 | pr | -2.732753 | -0.461641 | 516 |
| rpa_SiC_QZ-RPA_k6x6x6 | pr3 | -2.732853 | -0.462949 | 516 |
| rpa_SiC_QZ-RPA_k6x6x6_ref8 | master | -2.732818 | -0.463014 | 519 |
| rpa_SiC_QZ-RPA_k6x6x6_ref8 | pr3 | -2.732180 | -0.463871 | 522 |
| rpa_SiC_QZ-RPA_k6x6x6_reg1e-6_tik1e-8 | pr3 | -2.732837 | -0.462958 | 519 |
| rpa_SiC_QZ-RPA_k6x6x6_reg6 | master | -2.732841 | -0.462528 | 528 |
| rpa_SiC_QZ-RPA_k6x6x6_rs14 | pr3 | -2.732994 | -0.463660 | 675 |
| rpa_SiC_QZ-RPA_k6x6x6_rs14_ref8 | pr3 | -2.629483 | -61.741842 | 659 |
| rpa_Si_QZ-RPA_k6x6x6 | master | -2.120385 | -0.416647 | 297 |
| rpa_Si_QZ-RPA_k6x6x6 | pr | -2.121341 | -0.429216 | 302 |
| rpa_Si_QZ-RPA_k6x6x6 | pr3 | -2.121377 | -0.431695 | 292 |
| rpa_Si_QZ-RPA_k6x6x6_a5.310 | master | -2.157885 | -0.417424 | 325 |
| rpa_Si_QZ-RPA_k6x6x6_a5.310 | pr | -2.157364 | -0.431673 | 325 |
| rpa_Si_QZ-RPA_k6x6x6_a5.310 | pr3 | -2.157415 | -0.434120 | 324 |
| rpa_Si_QZ-RPA_k6x6x6_a5.310_ref8 | pr3 | -2.157127 | -0.435706 | 325 |
| rpa_Si_QZ-RPA_k6x6x6_a5.310_ri4 | pr3 | -2.157412 | -0.434132 | 395 |
| rpa_Si_QZ-RPA_k6x6x6_a5.310_ri5 | pr3 | -2.157414 | -0.434156 | 494 |
| rpa_Si_QZ-RPA_k6x6x6_a5.340 | master | -2.148175 | -0.417159 | 316 |
| rpa_Si_QZ-RPA_k6x6x6_a5.340 | pr | -2.148302 | -0.430890 | 316 |
| rpa_Si_QZ-RPA_k6x6x6_a5.340 | pr3 | -2.148369 | -0.433442 | 316 |
| rpa_Si_QZ-RPA_k6x6x6_a5.340_ref8 | pr3 | -2.148292 | -0.433702 | 319 |
| rpa_Si_QZ-RPA_k6x6x6_a5.340_ri4 | pr3 | -2.148365 | -0.433450 | 382 |
| rpa_Si_QZ-RPA_k6x6x6_a5.340_ri5 | pr3 | -2.148362 | -0.433469 | 481 |
| rpa_Si_QZ-RPA_k6x6x6_a5.370 | master | -2.138868 | -0.416974 | 310 |
| rpa_Si_QZ-RPA_k6x6x6_a5.370 | pr | -2.139336 | -0.430297 | 310 |
| rpa_Si_QZ-RPA_k6x6x6_a5.370 | pr3 | -2.139383 | -0.432812 | 311 |
| rpa_Si_QZ-RPA_k6x6x6_a5.370_ref8 | pr3 | -2.139356 | -0.433610 | 311 |
| rpa_Si_QZ-RPA_k6x6x6_a5.370_ri4 | pr3 | -2.139383 | -0.432824 | 376 |
| rpa_Si_QZ-RPA_k6x6x6_a5.370_ri5 | pr3 | -2.139382 | -0.432844 | 478 |
| rpa_Si_QZ-RPA_k6x6x6_a5.400 | master | -2.129494 | -0.416875 | 304 |
| rpa_Si_QZ-RPA_k6x6x6_a5.400 | pr | -2.130441 | -0.429719 | 304 |
| rpa_Si_QZ-RPA_k6x6x6_a5.400 | pr3 | -2.130493 | -0.432232 | 304 |
| rpa_Si_QZ-RPA_k6x6x6_a5.400_ref8 | pr3 | -2.130289 | -0.432455 | 305 |
| rpa_Si_QZ-RPA_k6x6x6_a5.400_ri4 | pr3 | -2.130487 | -0.432245 | 368 |
| rpa_Si_QZ-RPA_k6x6x6_a5.400_ri5 | pr3 | -2.130488 | -0.432270 | 460 |
| rpa_Si_QZ-RPA_k6x6x6_a5.430 | master | -2.120656 | -0.416699 | 297 |
| rpa_Si_QZ-RPA_k6x6x6_a5.430 | pr | -2.121642 | -0.429230 | 302 |
| rpa_Si_QZ-RPA_k6x6x6_a5.430 | pr3 | -2.121678 | -0.431711 | 298 |
| rpa_Si_QZ-RPA_k6x6x6_a5.430_ref8 | pr3 | -2.121755 | -0.432334 | 299 |
| rpa_Si_QZ-RPA_k6x6x6_a5.430_ri4 | pr3 | -2.121660 | -0.431722 | 360 |
| rpa_Si_QZ-RPA_k6x6x6_a5.430_ri5 | pr3 | -2.121673 | -0.431748 | 451 |
| rpa_Si_QZ-RPA_k6x6x6_a5.460 | master | -2.111530 | -0.416335 | 291 |
| rpa_Si_QZ-RPA_k6x6x6_a5.460 | pr | -2.112892 | -0.429022 | 296 |
| rpa_Si_QZ-RPA_k6x6x6_a5.460 | pr3 | -2.112930 | -0.431246 | 293 |
| rpa_Si_QZ-RPA_k6x6x6_a5.460_ref8 | pr3 | -2.113327 | -0.432303 | 286 |
| rpa_Si_QZ-RPA_k6x6x6_a5.460_ri4 | pr3 | -2.112935 | -0.431257 | 353 |
| rpa_Si_QZ-RPA_k6x6x6_a5.460_ri5 | pr3 | -2.112936 | -0.431278 | 434 |
| rpa_Si_QZ-RPA_k6x6x6_a5.490 | master | -2.102996 | -0.416702 | 287 |
| rpa_Si_QZ-RPA_k6x6x6_a5.490 | pr | -2.104236 | -0.428624 | 282 |
| rpa_Si_QZ-RPA_k6x6x6_a5.490 | pr3 | -2.104267 | -0.430828 | 285 |
| rpa_Si_QZ-RPA_k6x6x6_a5.490_ref8 | pr3 | -2.104284 | -0.431080 | 280 |
| rpa_Si_QZ-RPA_k6x6x6_a5.490_ri4 | pr3 | -2.104260 | -0.430836 | 344 |
| rpa_Si_QZ-RPA_k6x6x6_a5.490_ri5 | pr3 | -2.104269 | -0.430858 | 424 |
| rpa_Si_QZ-RPA_k6x6x6_a5.520 | master | -2.094003 | -0.416067 | 280 |
| rpa_Si_QZ-RPA_k6x6x6_a5.520 | pr | -2.095640 | -0.428319 | 275 |
| rpa_Si_QZ-RPA_k6x6x6_a5.520 | pr3 | -2.095686 | -0.430466 | 279 |
| rpa_Si_QZ-RPA_k6x6x6_a5.520_ref8 | pr3 | -2.095701 | -0.432695 | 275 |
| rpa_Si_QZ-RPA_k6x6x6_a5.520_ri4 | pr3 | -2.095680 | -0.430465 | 337 |
| rpa_Si_QZ-RPA_k6x6x6_a5.520_ri5 | pr3 | -2.095689 | -0.430492 | 415 |
| rpa_Si_QZ-RPA_k6x6x6_a5.550 | master | -2.085587 | -0.414304 | 269 |
| rpa_Si_QZ-RPA_k6x6x6_a5.550 | pr | -2.087129 | -0.428117 | 270 |
| rpa_Si_QZ-RPA_k6x6x6_a5.550 | pr3 | -2.087181 | -0.430152 | 271 |
| rpa_Si_QZ-RPA_k6x6x6_a5.550_ref8 | pr3 | -2.085517 | -0.434801 | 268 |
| rpa_Si_QZ-RPA_k6x6x6_a5.550_ri4 | pr3 | -2.087178 | -0.430147 | 328 |
| rpa_Si_QZ-RPA_k6x6x6_a5.550_ri5 | pr3 | -2.087170 | -0.430174 | 406 |
| rpa_Si_QZ-RPA_k6x6x6_ref8 | master | -2.121420 | -0.431747 | 296 |
| rpa_Si_QZ-RPA_k6x6x6_ref8 | pr3 | -2.121292 | -0.433628 | 300 |
| rpa_Si_QZ-RPA_k6x6x6_reg1e-6_tik1e-8 | pr3 | -2.121387 | -0.431698 | 296 |
| rpa_Si_QZ-RPA_k6x6x6_reg6 | master | -2.121383 | -0.430832 | 297 |
| rpa_Si_QZ-RPA_k6x6x6_rs14 | pr3 | -2.121185 | -0.431802 | 369 |
| rpa_Si_QZ-RPA_k6x6x6_rs14_ref8 | pr3 | -3.015836 | -172.328652 | 352 |

## Periodic RI-RS G0W0@PBE with k-points (cases, gw_*)

Indirect G0W0 and G0W0+SOC gaps in eV, wall time in s. _ref8 = REGULARIZATION_RI = TIKHONOV = 1E-8.

| case | binary | G0W0 gap | G0W0+SOC gap | wall |
|---|---|---|---|---|
| gw_2D_MoS2_aug-SZ2 | master | 2.442 | 2.361 | 61 |
| gw_2D_MoS2_aug-SZ2 | pr | 2.443 | 2.362 | 61 |
| gw_2D_MoS2_aug-SZ2 | pr3 | 2.443 | 2.363 | 53 |
| gw_2D_MoS2_aug-SZ2_ref8 | pr3 | 2.443 | 2.363 | 53 |
| gw_2D_MoS2_aug-TZ2 | master | 2.407 | 2.327 | 423 |
| gw_2D_MoS2_aug-TZ2 | pr | 2.408 | 2.328 | 425 |
| gw_2D_MoS2_aug-TZ2 | pr3 | 2.405 | 2.324 | 424 |
| gw_2D_MoS2_aug-TZ2_ref8 | pr3 | 2.405 | 2.325 | 425 |
| gw_2D_WSe2_aug-SZ2 | master | 2.242 | 1.942 | 51 |
| gw_2D_WSe2_aug-SZ2 | pr | 2.235 | 1.935 | 52 |
| gw_2D_WSe2_aug-SZ2 | pr3 | 2.235 | 1.935 | 44 |
| gw_2D_WSe2_aug-SZ2_ref8 | pr3 | 2.235 | 1.935 | 44 |
| gw_AlN_aug-SZ2 | master | 6.511 | 6.511 | 209 |
| gw_AlN_aug-SZ2 | pr | 6.511 | 6.511 | 211 |
| gw_AlN_aug-SZ2 | pr3 | 6.511 | 6.511 | 210 |
| gw_AlN_aug-SZ2_ref8 | pr3 | 6.545 | 6.544 | 208 |
| gw_Ar_aug-SZ2 | master | 12.990 | 12.927 | 166 |
| gw_Ar_aug-SZ2 | pr | 12.991 | 12.928 | 172 |
| gw_Ar_aug-SZ2 | pr3 | 12.991 | 12.927 | 168 |
| gw_Ar_aug-SZ2_ref8 | pr3 | 12.990 | 12.927 | 167 |
| gw_BN_cubic_aug-SZ2 | master | 6.296 | 6.289 | 194 |
| gw_BN_cubic_aug-SZ2 | pr | 6.294 | 6.287 | 199 |
| gw_BN_cubic_aug-SZ2 | pr3 | -13.535 | -0.821 | 222 |
| gw_BN_cubic_aug-SZ2_ref8 | pr3 | -53177.550 | -38022.257 | 313 |
| gw_BN_cubic_aug-SZ2_reg1e-4_tik1e-6 | pr3 | 6.296 | 6.289 | 194 |
| gw_BN_cubic_aug-SZ2_reg1e-5_tik1e-5 | pr3 | 6.284 | 6.280 | 191 |
| gw_BN_cubic_aug-SZ2_reg1e-6_tik1e-4 | pr3 | 6.288 | 6.281 | 196 |
| gw_BN_cubic_aug-SZ2_reg1e-6_tik1e-6 | master | 6.379 | 6.378 | 201 |
| gw_C_aug-SZ2 | master | 5.570 | 5.565 | 243 |
| gw_C_aug-SZ2 | pr | 5.575 | 5.571 | 247 |
| gw_C_aug-SZ2 | pr3 | 5.578 | 5.574 | 243 |
| gw_C_aug-SZ2_ref8 | pr3 | 5.578 | 5.574 | 245 |
| gw_CdS_wurtzite_GTH_q20_q6_aug-SZ2 | master | 2.013 |  | 512 |
| gw_CdS_wurtzite_GTH_q20_q6_aug-SZ2 | pr | 2.013 |  | 510 |
| gw_CdS_wurtzite_GTH_q20_q6_aug-SZ2 | pr3 | 2.013 |  | 498 |
| gw_CdS_wurtzite_GTH_q20_q6_aug-SZ2_ref8 | pr3 | 2.013 |  | 499 |
| gw_GaAs_GTH_q21_q5_aug-SZ2 | master | 1.131 |  | 182 |
| gw_GaAs_GTH_q21_q5_aug-SZ2 | pr | 1.137 |  | 184 |
| gw_GaAs_GTH_q21_q5_aug-SZ2 | pr3 | 1.136 |  | 174 |
| gw_GaAs_GTH_q21_q5_aug-SZ2_ref8 | pr3 | 1.125 |  | 172 |
| gw_LiF_aug-SZ2 | master | 14.296 | 14.284 | 250 |
| gw_LiF_aug-SZ2 | pr | 14.298 | 14.286 | 258 |
| gw_LiF_aug-SZ2 | pr3 | 14.248 | 14.236 | 252 |
| gw_LiF_aug-SZ2_ref8 | pr3 | -2766.152 | -1624.315 | 304 |
| gw_LiF_aug-TZ2 | master | 13.736 | 13.718 | 7343 |
| gw_LiF_aug-TZ2 | pr | 13.734 | 13.715 | 7338 |
| gw_LiF_aug-TZ2 | pr3 | 13.746 | 13.727 | 7575 |
| gw_LiF_aug-TZ2_ref8 | pr3 | 14.215 | 14.208 | 7250 |
| gw_MgO_aug-SZ2 | master | 7.613 | 7.601 | 169 |
| gw_MgO_aug-SZ2 | pr | 7.631 | 7.618 | 171 |
| gw_MgO_aug-SZ2 | pr3 | 7.637 | 7.625 | 166 |
| gw_MgO_aug-SZ2_ref8 | pr3 | 7.482 | 7.478 | 167 |
| gw_MgO_aug-TZ2 | master | 7.401 | 7.389 | 2207 |
| gw_MgO_aug-TZ2 | pr | 7.374 | 7.363 | 2208 |
| gw_MgO_aug-TZ2 | pr3 | -318.669 | -101.038 | 2302 |
| gw_MgO_aug-TZ2_ref8 | pr3 | -738194.163 | -628327.803 | 2448 |
| gw_NaCl_aug-SZ2 | master | 7.653 | 7.608 | 138 |
| gw_NaCl_aug-SZ2 | pr | 7.653 | 7.608 | 140 |
| gw_NaCl_aug-SZ2 | pr3 | 7.654 | 7.609 | 134 |
| gw_NaCl_aug-SZ2_ref8 | pr3 | 7.664 | 7.619 | 133 |
| gw_SiC_aug-SZ2 | master | 2.316 | 2.312 | 142 |
| gw_SiC_aug-SZ2 | pr | 2.320 | 2.315 | 145 |
| gw_SiC_aug-SZ2 | pr3 | 2.332 | 2.328 | 145 |
| gw_SiC_aug-SZ2_ref8 | pr3 | -526.456 | -372.112 | 263 |
| gw_Si_aug-SZ2 | master | 1.119 | 1.104 | 127 |
| gw_Si_aug-SZ2 | pr | 1.126 | 1.110 | 131 |
| gw_Si_aug-SZ2 | pr3 | 1.128 | 1.112 | 131 |
| gw_Si_aug-SZ2_ref8 | pr3 | 1.144 | 1.129 | 117 |
| gw_Si_aug-TZ2 | master | 1.165 | 1.149 | 983 |
| gw_Si_aug-TZ2 | pr | 1.168 | 1.152 | 986 |
| gw_Si_aug-TZ2 | pr3 | 1.167 | 1.152 | 987 |
| gw_Si_aug-TZ2_ref8 | pr3 | 1.168 | 1.152 | 994 |
| gw_TiO2_anatase_aug-SZ2 | master | 3.060 | 3.060 | 3445 |
| gw_TiO2_anatase_aug-SZ2 | pr | 3.086 | 3.085 | 3461 |
| gw_TiO2_anatase_aug-SZ2 | pr3 | 3.101 | 3.100 | 3423 |
| gw_TiO2_anatase_aug-SZ2_ref8 | pr3 | 3.100 | 3.100 | 3459 |
| gw_ZnS_GTH_q20_q6_aug-SZ2 | master | 3.334 | 3.313 | 225 |
| gw_ZnS_GTH_q20_q6_aug-SZ2 | pr | 3.332 | 3.312 | 225 |
| gw_ZnS_GTH_q20_q6_aug-SZ2 | pr3 | 3.327 | 3.307 | 210 |
| gw_ZnS_GTH_q20_q6_aug-SZ2_ref8 | pr3 | 3.322 | 3.301 | 208 |

## Periodic RI-RS RPA, cc-pVTZ-GTH-HF, 6x6x6 (cases, rpa_*; first set, before the switch to QZ-RPA)

| case | binary | E^EXX | E_c^RPA | wall |
|---|---|---|---|---|
| rpa_AlP_cc-pVTZ-GTH-HF_k6x6x6 | master | -2.226893 | -0.384359 | 41 |
| rpa_AlP_cc-pVTZ-GTH-HF_k6x6x6 | pr | -2.227011 | -0.385023 | 41 |
| rpa_AlP_cc-pVTZ-GTH-HF_k6x6x6 | pr3 | -2.226925 | -0.385148 | 35 |
| rpa_AlP_cc-pVTZ-GTH-HF_k6x6x6_ref8 | master | -2.219371 | -0.418083 | 36 |
| rpa_AlP_cc-pVTZ-GTH-HF_k6x6x6_ref8 | pr3 | -2.217763 | -0.422934 | 35 |
| rpa_AlP_cc-pVTZ-GTH-HF_k6x6x6_reg1e-6 | master | -2.227021 | -0.385104 | 39 |
| rpa_AlP_cc-pVTZ-GTH-HF_k6x6x6_reg1e-6 | pr | -2.227026 | -0.385139 | 41 |
| rpa_AlP_cc-pVTZ-GTH-HF_k6x6x6_reg1e-6_tik1e-8 | pr3 | -2.225389 | -0.397215 | 35 |
| rpa_AlP_cc-pVTZ-GTH-HF_k6x6x6_reg1e-8 | master | -2.227026 | -0.385138 | 41 |
| rpa_AlP_cc-pVTZ-GTH-HF_k6x6x6_reg1e-8 | pr | -2.227027 | -0.385139 | 39 |
| rpa_AlP_cc-pVTZ-GTH-HF_k6x6x6_rs8 | pr3 | -2.226983 | -0.385117 | 31 |
| rpa_AlP_cc-pVTZ-GTH-HF_k6x6x6_rs8_ref8 | pr3 | -2.226976 | -0.385149 | 31 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6 | master | -3.382135 | -0.446061 | 77 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6 | pr | -3.384646 | -0.453698 | 78 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6 | pr3 | -3.384922 | -0.454293 | 69 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_a3.535 | master | -3.434331 | -0.447381 | 85 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_a3.535 | pr | -3.435938 | -0.452788 | 86 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_a3.535 | pr3 | -3.436048 | -0.453376 | 78 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_a3.535_ref8 | pr3 | -3.341162 | -1.447316 | 77 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_a3.555 | master | -3.420907 | -0.446506 | 83 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_a3.555 | pr | -3.422867 | -0.452964 | 82 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_a3.555 | pr3 | -3.423097 | -0.453451 | 75 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_a3.555_ref8 | pr3 | -3.495912 | -2.189579 | 74 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_a3.575 | master | -3.407916 | -0.446556 | 82 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_a3.575 | pr | -3.409974 | -0.453175 | 81 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_a3.575 | pr3 | -3.410191 | -0.453576 | 75 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_a3.575_ref8 | pr3 | -3.397699 | -0.683830 | 73 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_a3.595 | master | -3.395135 | -0.446999 | 80 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_a3.595 | pr | -3.397235 | -0.453406 | 80 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_a3.595 | pr3 | -3.397482 | -0.453683 | 74 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_a3.595_ref8 | pr3 | -3.417420 | -0.755690 | 72 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_a3.615 | master | -3.382135 | -0.446061 | 78 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_a3.615 | pr | -3.384646 | -0.453698 | 78 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_a3.615 | pr3 | -3.384922 | -0.454292 | 70 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_a3.615_ref8 | pr3 | -3.463491 | -1.071284 | 69 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_a3.635 | master | -3.370170 | -0.448100 | 76 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_a3.635 | pr | -3.372229 | -0.454001 | 75 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_a3.635 | pr3 | -3.372498 | -0.454463 | 68 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_a3.635_ref8 | pr3 | -3.532947 | -0.712239 | 68 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_a3.655 | master | -3.358111 | -0.449524 | 75 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_a3.655 | pr | -3.359967 | -0.454410 | 76 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_a3.655 | pr3 | -3.360216 | -0.454965 | 66 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_a3.655_ref8 | pr3 | -3.378087 | -0.858195 | 66 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_a3.675 | master | -3.345829 | -0.449369 | 73 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_a3.675 | pr | -3.347860 | -0.454763 | 74 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_a3.675 | pr3 | -3.348092 | -0.455330 | 66 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_a3.675_ref8 | pr3 | -3.484524 | -1.096309 | 64 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_a3.695 | master | -3.333804 | -0.449657 | 69 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_a3.695 | pr | -3.335867 | -0.455181 | 68 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_a3.695 | pr3 | -3.336054 | -0.455742 | 64 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_a3.695_ref8 | pr3 | -3.371409 | -0.535103 | 63 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_ref8 | master | -3.434047 | -0.564025 | 69 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_ref8 | pr3 | -3.464097 | -1.077064 | 69 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_reg1e-6 | master | -3.384866 | -0.454194 | 79 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_reg1e-6 | pr | -3.384911 | -0.454253 | 78 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_reg1e-6_tik1e-8 | pr3 | -3.387688 | -0.455983 | 69 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_reg1e-8 | master | -3.384919 | -0.454250 | 79 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_reg1e-8 | pr | -3.384919 | -0.454587 | 79 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_rs8 | pr3 | -3.384905 | -0.454132 | 51 |
| rpa_BN_cc-pVTZ-GTH-HF_k6x6x6_rs8_ref8 | pr3 | -3.385121 | -0.463912 | 51 |
| rpa_C_cc-pVTZ-GTH-HF_k6x6x6 | master | -3.197400 | -0.466926 | 80 |
| rpa_C_cc-pVTZ-GTH-HF_k6x6x6 | pr | -3.198640 | -0.470147 | 80 |
| rpa_C_cc-pVTZ-GTH-HF_k6x6x6 | pr3 | -3.198772 | -0.470586 | 73 |
| rpa_C_cc-pVTZ-GTH-HF_k6x6x6_ref8 | master | -3.198281 | -0.480505 | 72 |
| rpa_C_cc-pVTZ-GTH-HF_k6x6x6_ref8 | pr3 | -3.195797 | -0.489286 | 71 |
| rpa_C_cc-pVTZ-GTH-HF_k6x6x6_reg1e-6 | master | -3.198702 | -0.470498 | 80 |
| rpa_C_cc-pVTZ-GTH-HF_k6x6x6_reg1e-6 | pr | -3.198723 | -0.470587 | 79 |
| rpa_C_cc-pVTZ-GTH-HF_k6x6x6_reg1e-6_tik1e-8 | pr3 | -3.198563 | -0.473196 | 72 |
| rpa_C_cc-pVTZ-GTH-HF_k6x6x6_reg1e-8 | master | -3.198726 | -0.470602 | 81 |
| rpa_C_cc-pVTZ-GTH-HF_k6x6x6_reg1e-8 | pr | -3.198726 | -0.470606 | 79 |
| rpa_C_cc-pVTZ-GTH-HF_k6x6x6_rs8 | pr3 | -3.198714 | -0.470561 | 50 |
| rpa_C_cc-pVTZ-GTH-HF_k6x6x6_rs8_ref8 | pr3 | -3.198807 | -0.470682 | 52 |
| rpa_MgO_cc-pVTZ-GTH-HF_k6x6x6 | master | -11.638387 | -0.579934 | 100 |
| rpa_MgO_cc-pVTZ-GTH-HF_k6x6x6 | pr | -11.642629 | -0.582818 | 100 |
| rpa_MgO_cc-pVTZ-GTH-HF_k6x6x6 | pr3 | -11.642882 | -0.583396 | 65 |
| rpa_MgO_cc-pVTZ-GTH-HF_k6x6x6_ref8 | master | -11.642925 | -0.583396 | 66 |
| rpa_MgO_cc-pVTZ-GTH-HF_k6x6x6_ref8 | pr3 | -11.642921 | -0.583398 | 64 |
| rpa_MgO_cc-pVTZ-GTH-HF_k6x6x6_reg1e-6 | master | -11.642828 | -0.583252 | 99 |
| rpa_MgO_cc-pVTZ-GTH-HF_k6x6x6_reg1e-6 | pr | -11.642881 | -0.583454 | 99 |
| rpa_MgO_cc-pVTZ-GTH-HF_k6x6x6_reg1e-6_tik1e-8 | pr3 | -11.642914 | -0.583380 | 65 |
| rpa_MgO_cc-pVTZ-GTH-HF_k6x6x6_reg1e-8 | master | -11.642883 | -0.583471 | 103 |
| rpa_MgO_cc-pVTZ-GTH-HF_k6x6x6_reg1e-8 | pr | -11.642883 | -0.583471 | 101 |
| rpa_MgO_cc-pVTZ-GTH-HF_k6x6x6_rs8 | pr3 | -11.642800 | -0.583593 | 54 |
| rpa_MgO_cc-pVTZ-GTH-HF_k6x6x6_rs8_ref8 | pr3 | -11.642476 | -0.583295 | 56 |
| rpa_SiC_cc-pVTZ-GTH-HF_k6x6x6 | master | -2.729977 | -0.423615 | 172 |
| rpa_SiC_cc-pVTZ-GTH-HF_k6x6x6 | pr | -2.731456 | -0.429994 | 106 |
| rpa_SiC_cc-pVTZ-GTH-HF_k6x6x6_eigval1e-7 | master | -2.730004 | -0.423123 | 91 |
| rpa_SiC_cc-pVTZ-GTH-HF_k6x6x6_eigval1e-7 | pr | -2.731475 | -0.429517 | 94 |
| rpa_SiC_cc-pVTZ-GTH-HF_k6x6x6_eigval1e-7 | pr3 | -2.731518 | -0.432853 | 81 |
| rpa_SiC_cc-pVTZ-GTH-HF_k6x6x6_eigval1e-7_ref8 | master | -2.676074 | -2.887653 | 82 |
| rpa_SiC_cc-pVTZ-GTH-HF_k6x6x6_eigval1e-7_ref8 | pr3 | -1.951457 | -23.039596 | 80 |
| rpa_SiC_cc-pVTZ-GTH-HF_k6x6x6_eigval1e-7_reg1e-6_tik1e-8 | pr3 | -2.708184 | -0.651067 | 79 |
| rpa_SiC_cc-pVTZ-GTH-HF_k6x6x6_eigval1e-7_rs8 | pr3 | -2.731591 | -0.429219 | 58 |
| rpa_SiC_cc-pVTZ-GTH-HF_k6x6x6_eigval1e-7_rs8_ref8 | pr3 | -2.732056 | -0.449883 | 60 |
| rpa_SiC_cc-pVTZ-GTH-HF_k6x6x6_reg1e-6 (did not finish) | master |  |  | 148 |
| rpa_SiC_cc-pVTZ-GTH-HF_k6x6x6_reg1e-6 | pr | -2.731542 | -0.430519 | 118 |
| rpa_SiC_cc-pVTZ-GTH-HF_k6x6x6_reg1e-8 | master | -2.731545 | -0.430507 | 217 |
| rpa_SiC_cc-pVTZ-GTH-HF_k6x6x6_reg1e-8 (did not finish) | pr |  |  | 146 |
| rpa_Si_cc-pVQZ-GTH-HF_k6x6x6_ri3_a5.31 | pr3 | -2.157577 | -0.432186 | 260 |
| rpa_Si_cc-pVQZ-GTH-HF_k6x6x6_ri3_a5.34 (did not finish) | pr3 |  |  |  |
| rpa_Si_cc-pVQZ-GTH-HF_k6x6x6_ri3_a5.43 | pr3_eps_scf1e-7 | -2.121860 | -0.429518 | 261 |
| rpa_Si_cc-pVQZ-GTH-HF_k6x6x6_ri3_a5.46 | pr3 | -2.113122 | -0.429058 | 235 |
| rpa_Si_cc-pVQZ-GTH-HF_k6x6x6_ri3_a5.49 | pr3 | -2.104464 | -0.428551 | 230 |
| rpa_Si_cc-pVQZ-GTH-HF_k6x6x6_ri3_a5.52 | pr3 | -2.095876 | -0.428154 | 223 |
| rpa_Si_cc-pVQZ-GTH-HF_k6x6x6_ri3_a5.55 | pr3 | -2.087367 | -0.427807 | 219 |
| rpa_Si_cc-pVQZ-GTH-HF_k6x6x6_ri4_a5.31 | pr3 | -2.157588 | -0.432157 | 332 |
| rpa_Si_cc-pVQZ-GTH-HF_k6x6x6_ri4_a5.34 (did not finish) | pr3 |  |  |  |
| rpa_Si_cc-pVQZ-GTH-HF_k6x6x6_ri4_a5.37 (did not finish) | pr3 |  |  |  |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6 | master | -2.117845 | -0.396610 | 58 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6 | pr | -2.118665 | -0.398586 | 58 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6 | pr3 | -2.118183 | -0.399655 | 53 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a5.31 | master | -2.153589 | -0.398088 | 59 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a5.31 | pr | -2.154588 | -0.400917 | 59 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a5.31 | pr3 | -2.154322 | -0.401209 | 55 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a5.31_ref8 | pr3 | -4.514178 | -10.683448 | 56 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a5.34 | master | -2.144582 | -0.397668 | 58 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a5.34 | pr | -2.145566 | -0.400266 | 59 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a5.34 | pr3 | -2.145652 | -0.400515 | 55 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a5.34_ref8 | pr3 | -2.103622 | -4.747439 | 55 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a5.37 | master | -2.135742 | -0.397454 | 58 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a5.37 | pr | -2.136601 | -0.399664 | 58 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a5.37 | pr3 | -2.137034 | -0.399894 | 55 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a5.37_ref8 | pr3 | -15.093868 | -61.083673 | 53 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a5.40 | master | -2.126935 | -0.397085 | 56 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a5.40 | pr | -2.127751 | -0.399110 | 56 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a5.40 | pr3 | -2.127473 | -0.399394 | 52 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a5.40_ref8 | pr3 | -0.114605 | -46.631942 | 52 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a5.43 | master | -2.118101 | -0.396561 | 56 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a5.43 | pr | -2.118959 | -0.398594 | 58 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a5.43 | pr3 | -2.119233 | -0.398850 | 51 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a5.43_ref8 | pr3 | -0.302691 | -82.735386 | 52 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a5.46 | master | -2.109383 | -0.396226 | 54 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a5.46 | pr | -2.110242 | -0.398137 | 53 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a5.46 | pr3 | -2.110228 | -0.398436 | 49 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a5.46_ref8 | pr3 | -1.786540 | -4.633870 | 49 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a5.49 | master | -2.100725 | -0.395839 | 53 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a5.49 | pr | -2.101600 | -0.397717 | 54 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a5.49 | pr3 | -2.101425 | -0.397929 | 49 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a5.49_ref8 | pr3 | -2.799825 | -4.511684 | 49 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a5.52 | master | -2.092181 | -0.395520 | 53 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a5.52 | pr | -2.093045 | -0.397356 | 53 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a5.52 | pr3 | -2.093354 | -0.397530 | 48 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a5.52_ref8 | pr3 | -3.126780 | -3.553281 | 47 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a5.55 | master | -2.083768 | -0.395293 | 53 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a5.55 | pr | -2.084572 | -0.397042 | 53 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a5.55 | pr3 | -2.085059 | -0.397321 | 48 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_a5.55_ref8 | pr3 | -1.177461 | -15.265165 | 47 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_ref8 | master | -2.578996 | -7.945158 | 52 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_ref8 | pr3 | -14.865935 | -41.744445 | 51 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_reg1e-6 | master | -2.118699 | -0.398691 | 58 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_reg1e-6 | pr | -2.118704 | -0.398728 | 58 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_reg1e-6_tik1e-8 | pr3 | -2.515011 | -1.540656 | 52 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_reg1e-8 | master | -2.118701 | -0.398645 | 56 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_reg1e-8 | pr | -2.118707 | -0.398672 | 58 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_rs8 | pr3 | -2.118700 | -0.398727 | 42 |
| rpa_Si_cc-pVTZ-GTH-HF_k6x6x6_rs8_ref8 | pr3 | -2.118479 | -0.398995 | 40 |

## Other runs (SCF diagnostics of SiC, PBE only)

diag_SiC_pbe_base, diag_SiC_pbe_cutoff1600, diag_SiC_pbe_eigval1e-6, diag_SiC_pbe_eigval1e-7, diag_SiC_pbe_eigval1e-8

## Molecular RI-RS G0W0@PBE, GW100, AUTO_RI, aug-SZV-MOLOPT-GTH-tier-2 (cases_gw100)

```
compared 100 of 100 molecules
mean |dgap| 1.6 meV, max |dgap| 25 meV (80_OCSe)
|dgap| <= 1 meV: 67, <= 10 meV: 97, > 50 meV: 0
largest: 80_OCSe +25, 62_NaCl -20, 40_GeH4 -15, 90_C6H5NH2 -6, 51_SH2 -6, 42_Si5H12 -6, 07_Li2 -6, 24_C2H4 +5
wall time sum master 4244 s, PR 4259 s

molecule        HOMO master   HOMO PR  LUMO master   LUMO PR  gap master    gap PR  dgap meV  t master s  t PR s
01_He               -21.963   -21.963        6.484     6.484      28.447    28.447         0          22      21
02_Ne               -18.630   -18.630        6.282     6.282      24.912    24.913         1          18      18
03_Ar               -14.086   -14.086        5.808     5.808      19.894    19.894         0          17      16
04_Kr               -12.591   -12.591        2.905     2.905      15.496    15.496         0          17      17
05_Xe               -10.675   -10.675        3.839     3.839      14.514    14.514         0          18      17
06_H2               -15.053   -15.046        2.689     2.693      17.741    17.739        -2          38      38
07_Li2               -4.859    -4.854        0.567     0.567       5.427     5.421        -6          34      34
08_Na2               -4.825    -4.825        0.060     0.060       4.885     4.886         1          35      35
09_Na4               -3.912    -3.912       -0.458    -0.458       3.454     3.454         0          42      44
10_Na6               -3.985    -3.985       -0.338    -0.338       3.647     3.647         0          52      52
11_K2                -3.636    -3.636       -0.304    -0.304       3.332     3.332         0          40      41
12_Rb2               -3.512    -3.512       -0.134    -0.134       3.378     3.378         0          44      45
13_N2               -14.055   -14.055        3.328     3.328      17.382    17.382         0          37      37
14_P2                -9.593    -9.593        0.326     0.325       9.919     9.918        -1          32      34
15_As2               -8.786    -8.786        0.351     0.350       9.137     9.137         0          35      35
16_F2               -14.039   -14.037        0.911     0.911      14.950    14.949        -1          35      34
17_Cl2              -10.143   -10.143        0.068     0.068      10.210    10.211         1          33      33
18_Br2               -9.679    -9.679       -0.692    -0.692       8.988     8.988         0          39      38
19_I2                -8.424    -8.424       -0.901    -0.901       7.523     7.523         0          34      34
20_CH4              -13.170   -13.169        1.688     1.687      14.858    14.857        -1          39      42
21_C2H6             -11.657   -11.652        1.597     1.596      13.253    13.248        -5          43      41
22_C3H8             -11.003   -11.003        1.524     1.524      12.527    12.526        -1          44      45
23_C4H10            -10.605   -10.608        1.491     1.491      12.096    12.098         2          51      51
24_C2H4              -9.598    -9.604        1.847     1.847      11.446    11.451         5          40      41
25_C2H2             -10.298   -10.297        1.954     1.954      12.252    12.251        -1          43      43
26_C4               -10.054   -10.054       -2.353    -2.353       7.701     7.701         0          39      40
27_C3H6              -9.809    -9.807        1.697     1.697      11.506    11.504        -2          43      39
28_C6H6              -8.334    -8.334        1.525     1.524       9.859     9.858        -1          49      50
29_C8H8              -7.409    -7.410        0.738     0.737       8.147     8.147         0          50      49
30_C5H6              -7.681    -7.682        1.509     1.509       9.190     9.190         0          46      47
31_C2H3F             -9.418    -9.417        1.795     1.795      11.213    11.213         0          42      42
32_C2H3Cl            -8.951    -8.952        2.100     2.099      11.051    11.051         0          47      48
33_C2H3Br            -8.270    -8.270        1.869     1.870      10.140    10.140         0          50      50
34_C2H3I             -8.218    -8.217        1.702     1.701       9.920     9.918        -2          46      48
35_CF4              -14.356   -14.356        2.629     2.629      16.986    16.986         0          27      28
36_CCl4             -10.038   -10.038        1.004     1.004      11.043    11.043         0          41      41
37_CBr4              -9.239    -9.239        0.184     0.183       9.423     9.423         0          42      42
38_CI4               -7.988    -7.987       -0.073    -0.071       7.915     7.915         0          47      47
39_SiH4             -11.689   -11.690        1.784     1.783      13.473    13.474         1          42      41
40_GeH4             -11.332   -11.317        1.679     1.679      13.011    12.996       -15          41      41
41_Si2H6             -9.771    -9.769        1.563     1.564      11.334    11.332        -2          45      47
42_Si5H12            -8.449    -8.441        0.852     0.854       9.301     9.295        -6          45      45
43_LiH               -6.528    -6.528        0.788     0.789       7.316     7.316         0          44      44
44_KH                -4.604    -4.604        0.045     0.043       4.650     4.646        -4          61      60
45_BH3              -12.183   -12.188        0.559     0.558      12.742    12.746         4          43      43
46_B2H6             -11.202   -11.201        1.490     1.489      12.692    12.690        -2          45      45
47_NH3               -9.056    -9.056        1.550     1.550      10.606    10.606         0          44      44
48_HN3               -9.721    -9.720        1.803     1.803      11.524    11.523        -1          46      47
49_PH3               -9.275    -9.276        1.729     1.732      11.005    11.007         2          42      44
50_AsH3              -9.497    -9.497        1.743     1.743      11.240    11.240         0          42      42
51_SH2               -9.150    -9.150        1.905     1.898      11.054    11.048        -6          38      38
52_HF               -13.892   -13.893        1.605     1.603      15.497    15.496        -1          41      42
53_HCl              -11.048   -11.050        2.520     2.515      13.567    13.566        -1          39      39
54_LiF               -8.650    -8.650        0.854     0.854       9.504     9.504         0          45      45
55_MgF2             -11.129   -11.129        0.231     0.231      11.360    11.360         0          42      43
56_TiF4             -12.763   -12.763       -0.003    -0.003      12.759    12.759         0          39      39
57_AlF3             -13.129   -13.129        1.118     1.118      14.248    14.248         0          47      47
58_BF               -10.303   -10.303        1.850     1.851      12.154    12.154         0          41      40
59_SF4              -11.169   -11.169        1.115     1.115      12.284    12.284         0          41      42
60_BrK               -6.498    -6.499       -0.131    -0.132       6.367     6.367         0          49      49
61_GaCl              -9.183    -9.183        0.365     0.362       9.548     9.546        -2          38      39
62_NaCl              -7.444    -7.431        0.065     0.058       7.508     7.488       -20          51      51
63_MgCl2            -10.018   -10.021        0.080     0.081      10.098    10.102         4          37      36
64_AlI3              -8.462    -8.462       -0.185    -0.185       8.277     8.276        -1          37      36
65_BN               -10.531   -10.530       -3.337    -3.337       7.194     7.193        -1          44      44
66_NCH              -12.388   -12.389        1.954     1.954      14.342    14.344         2          44      44
67_PN               -10.639   -10.639        0.870     0.870      11.509    11.509         0          42      43
68_N2H4              -8.174    -8.174        1.306     1.306       9.480     9.480         0          44      43
69_H2CO              -9.905    -9.903        1.550     1.548      11.455    11.452        -3          43      44
70_CH3OH             -9.743    -9.743        1.665     1.665      11.408    11.409         1          45      46
71_C2H5OH            -9.328    -9.328        1.541     1.542      10.869    10.870         1          50      50
72_C2H4O             -9.089    -9.089        1.490     1.490      10.579    10.580         1          49      50
73_C4H10O4           -8.578    -8.579        1.494     1.494      10.073    10.073         0          47      46
74_HCOOH            -10.590   -10.590        1.843     1.844      12.433    12.434         1          49      48
75_H2O2             -10.181   -10.181        1.779     1.779      11.960    11.960         0          42      41
76_H2O              -10.660   -10.659        1.548     1.548      12.208    12.207        -1          46      46
77_CO2              -13.200   -13.200        2.745     2.745      15.945    15.945         0          44      44
78_CS2               -9.094    -9.094        0.544     0.547       9.638     9.641         3          42      42
79_OCS              -10.463   -10.464        1.789     1.789      12.252    12.253         1          41      43
80_OCSe              -9.738    -9.739        1.616     1.640      11.354    11.379        25          45      46
81_CO               -12.817   -12.817        1.060     1.060      13.877    13.877         0          34      35
82_O3               -10.871   -10.872       -1.612    -1.612       9.259     9.260         1          42      43
83_SO2              -11.627   -11.627       -0.572    -0.572      11.055    11.055         0          40      42
84_BeO               -9.453    -9.452       -1.380    -1.380       8.073     8.072        -1          41      41
85_MgO               -6.491    -6.491       -1.332    -1.332       5.158     5.158         0          45      45
86_C7H8              -7.971    -7.972        1.438     1.436       9.408     9.408         0          51      51
87_C8H10             -7.920    -7.920        1.420     1.419       9.339     9.340         1          58      59
88_C6F6              -8.789    -8.789        1.055     1.054       9.844     9.843        -1          42      42
89_C6H5OH            -7.711    -7.710        1.400     1.400       9.111     9.110        -1          53      53
90_C6H5NH2           -6.923    -6.924        1.422     1.415       8.345     8.339        -6          46      47
91_C5H5N             -8.417    -8.418        1.212     1.211       9.629     9.629         0          46      46
92_guanine           -7.122    -7.123        0.906     0.906       8.028     8.028         0          57      56
93_adenine           -7.308    -7.308        1.170     1.169       8.478     8.477        -1          54      55
94_cytosine          -7.744    -7.744        0.849     0.848       8.593     8.592        -1          57      56
95_thymine           -8.263    -8.264        0.565     0.564       8.828     8.828         0          53      53
96_uracil            -8.662    -8.663        0.515     0.515       9.177     9.177         0          51      51
97_urea              -8.797    -8.797        1.138     1.138       9.934     9.935         1          48      48
98_Ag2               -7.255    -7.255       -0.463    -0.463       6.792     6.792         0          41      39
99_Cu2               -4.243    -4.243       -0.034    -0.034       4.209     4.209         0          44      43
100_CuCN             -7.648    -7.648       -1.268    -1.268       6.380     6.380         0          48      48
```
