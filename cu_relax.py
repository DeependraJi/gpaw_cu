from ase.build import bulk
from ase.optimize import BFGS
from gpaw import GPAW, PW, FermiDirac

cu = bulk('Cu', 'fcc', a=3.642, cubic=True)   # 4-atom cubic cell
cu.positions[0] += [0.15, 0.0, 0.0]            # push atom 0 by 0.15 Å along x

cu.calc = GPAW(mode=PW(400), xc='PBE', kpts=(6, 6, 6),
               occupations=FermiDirac(0.1), txt='relax.txt')

print("forces before (eV/Å):")
print(cu.get_forces())

opt = BFGS(cu, trajectory='relax.traj')
opt.run(fmax=0.02)

print("forces after (eV/Å):")
print(cu.get_forces())
print("final energy (eV):", cu.get_potential_energy())
print(cu.positions)
