from ase.build import bulk
from gpaw import GPAW, PW

for ecut in range(300, 701, 100):
    cu = bulk('Cu', 'fcc', a=3.64)
    cu.calc = GPAW(mode=PW(ecut), xc='PBE', kpts=(8, 8, 8), txt=None)
    print(f"ecut = {ecut} eV   E = {cu.get_potential_energy():.4f} eV")
