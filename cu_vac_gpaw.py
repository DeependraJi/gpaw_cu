from ase.build import bulk
from ase.optimize import BFGS
from gpaw import GPAW, PW, FermiDirac

def make_calc(label):
    return GPAW(mode=PW(400), xc='PBE', kpts=(3, 3, 3),
                occupations=FermiDirac(0.1), txt=label)

perfect = bulk('Cu', 'fcc', a=3.642, cubic=True) * (2, 2, 2)   # 32 atoms
perfect.calc = make_calc('perfect.txt')
e_perf = perfect.get_potential_energy()
print("perfect:", len(perfect), "atoms, E =", e_perf, flush=True)

vac = perfect.copy()
del vac[0]
vac.calc = make_calc('vac.txt')
BFGS(vac, trajectory='vac.traj', logfile='vac_opt.log').run(fmax=0.05)
e_vac = vac.get_potential_energy()

N = len(perfect)
print(f"E_vac = {e_vac - (N - 1) / N * e_perf:.3f} eV")
