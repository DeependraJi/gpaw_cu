from ase.build import bulk
from gpaw import GPAW, PW

for k in [4, 6, 8, 10, 12, 14]:
    cu = bulk('Cu', 'fcc', a=3.64)
    cu.calc = GPAW(mode=PW(600), xc='PBE', kpts=(k, k, k), txt=None)
    print(f"k = {k}x{k}x{k}   E = {cu.get_potential_energy():.4f} eV")
