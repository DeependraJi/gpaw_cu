import numpy as np
from ase.build import bulk
from gpaw import GPAW, PW, FermiDirac

a0, B = 3.642, 138.0          # from your EOS result (GPa)
GPA = 160.2177                # eV/Å^3 -> GPa
deltas = np.array([-0.02, -0.01, 0.0, 0.01, 0.02])

def energy(cell_strain):
    cu = bulk('Cu', 'fcc', a=a0, cubic=True)   # 4-atom cubic cell
    cu.set_cell(cu.cell @ cell_strain, scale_atoms=True)
    cu.calc = GPAW(mode=PW(600), xc='PBE', kpts=(10, 10, 10), occupations=FermiDirac(0.05), txt=None)
    return cu.get_potential_energy(), cu.get_volume()

E1, E2 = [], []
for d in deltas:
    e1, v0 = energy(np.diag([1 + d, 1 - d, 1 / (1 - d**2)]))
    e2, _ = energy(np.array([[1, d, 0], [d, 1, 0], [0, 0, 1 / (1 - d**2)]]))
    E1.append(e1); E2.append(e2)
    print(f"delta = {d:+.3f}   E1 = {e1:.5f}   E2 = {e2:.5f}")

c11_c12 = np.polyfit(deltas**2, E1, 1)[0] / v0 * GPA
c44 = np.polyfit(deltas**2, E2, 1)[0] / (2 * v0) * GPA
c11 = B + 2 * c11_c12 / 3
c12 = B - c11_c12 / 3
print(f"C11 = {c11:.0f} GPa   C12 = {c12:.0f} GPa   C44 = {c44:.0f} GPa")
