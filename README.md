# gpaw_cu: bulk Cu DFT with GPAW

Settings: PBE, plane-wave cutoff 600 eV, 8x8x8 k-points for the equation of state (both converged).

## Results (PBE)

| Quantity | Value |
|---|---|
| a0 | 3.642 Å |
| B | 138 GPa |
| C11 - C12 | 67 / 58 / 55 GPa at k = 10 / 14 / 18 (still converging) |
| C44 | 82 GPa (k = 10x10x10, k-convergence not yet tested) |
| C11, C12 (estimated from B and C11 - C12) | about 175, 120 GPa |

Note: a coarse 6x6x6 grid gave C44 = 52 GPa, showing that elastic constants of metals need much denser k-grids than the equation of state.

## Scripts

- cu_bulk.py: energy vs lattice constant
- cu_eos.py: equation of state (a0, B)
- cu_conv_cutoff.py, cu_conv_kpts.py: convergence tests
- cu_elastic.py, cu_cprime.py: elastic constants
- build_crystal.py: building crystals with ASE
- cu_relax.py:relaxation example
- cu_md.py, cu_nvt.py:MD with EMT
- cu_vac_gpaw.py: vacancy energy 1.056 eV (32 atoms, not converged)
