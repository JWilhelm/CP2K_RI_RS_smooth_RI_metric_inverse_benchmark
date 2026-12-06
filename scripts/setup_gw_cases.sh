#!/bin/bash
# GW cases of the benchmark: inputs of the GW benchmark repository JWilhelm/CP2K_GW_RIRS_Bandstructures_3D_2D
# (copy in 0172_gw_solids_sample/repo), unchanged; monolayers with the 16x16x1 inputs. Usage: setup_gw_cases.sh (in the run folder)
set -e
REPO=/scratch/hpc-prf-dyncrys/eprop2d1_Jan/29_RPA_RIRS_small_cell_full_kp/0172_gw_solids_sample/repo
copy_case() {
  src=$REPO/$1/$2; [ -d ${src}_k16 ] && src=${src}_k16
  mkdir -p cases/gw_$1_$2; cp $src/input.inp cases/gw_$1_$2/
}
for m in Si C SiC BN_cubic MgO LiF NaCl AlN GaAs_GTH_q21_q5 CdS_wurtzite_GTH_q20_q6 ZnS_GTH_q20_q6 Ar 2D_MoS2 2D_WSe2 TiO2_anatase; do
  copy_case $m aug-SZ2
done
for m in Si MgO LiF 2D_MoS2; do
  copy_case $m aug-TZ2
done
