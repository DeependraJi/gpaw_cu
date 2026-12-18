from ase.build import bulk
from ase.calculators.emt import EMT
from ase.optimize import BFGS

def vac_energy(n):
    perfect = bulk('Cu', 'fcc', a=3.61, cubic=True) * (n, n, n)
    perfect.calc = EMT()
    e_perf = perfect.get_potential_energy()
    N = len(perfect)

    vac = perfect.copy()
    del vac[0]                      # remove one atom
    vac.calc = EMT()
    BFGS(vac, logfile=None).run(fmax=0.01)
    e_vac = vac.get_potential_energy()

    return N, e_vac - (N - 1) / N * e_perf

for n in [2, 3, 4, 5]:
    N, ev = vac_energy(n)
    print(f"{N:4d} atoms   E_vac = {ev:.3f} eV")
