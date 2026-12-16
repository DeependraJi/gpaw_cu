import numpy as np
from ase.build import bulk
from gpaw import GPAW, PW

for a in np.linspace(3.5, 3.7, 5):
    cu = bulk('Cu', 'fcc', a=a)
    cu.calc = GPAW(mode=PW(400), xc='PBE', kpts=(8, 8, 8), txt=None)
    print(f"a = {a:.3f} Å   E = {cu.get_potential_energy():.4f} eV")
