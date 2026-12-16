import numpy as np
from ase.build import bulk
from ase.eos import EquationOfState
from ase.units import kJ
from gpaw import GPAW, PW

volumes, energies = [], []
for a in np.linspace(3.55, 3.75, 9):
    cu = bulk('Cu', 'fcc', a=a)
    cu.calc = GPAW(mode=PW(600), xc='PBE', kpts=(8, 8, 8), txt=None)
    volumes.append(cu.get_volume())
    energies.append(cu.get_potential_energy())

v0, e0, B = EquationOfState(volumes, energies).fit()
a0 = (4 * v0) ** (1 / 3)
print(f"a0 = {a0:.3f} Å   B = {B / kJ * 1e24:.0f} GPa")
