import numpy as np
from ase.build import bulk
from gpaw import GPAW, PW, FermiDirac

a0, GPA, d = 3.642, 160.2177, 0.02

def energy(k, strain):
    cu = bulk('Cu', 'fcc', a=a0, cubic=True)
    cu.set_cell(cu.cell @ strain, scale_atoms=True)
    cu.calc = GPAW(mode=PW(500), xc='PBE', kpts=(k, k, k),
                   occupations=FermiDirac(0.05), txt='cprime.txt')
    return cu.get_potential_energy(), cu.get_volume()

for k in [18]:
    e0, v = energy(k, np.eye(3))
    e1, _ = energy(k, np.diag([1 + d, 1 - d, 1 / (1 - d**2)]))
    print(f"k = {k}   C11-C12 = {(e1 - e0) / d**2 / v * GPA:.0f} GPa")
