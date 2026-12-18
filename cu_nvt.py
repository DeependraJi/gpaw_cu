import numpy as np
from ase.build import bulk
from ase.calculators.emt import EMT
from ase.md.langevin import Langevin
from ase.md.velocitydistribution import MaxwellBoltzmannDistribution
from ase import units

cu = bulk('Cu', 'fcc', a=3.61, cubic=True) * (4, 4, 4)
cu.calc = EMT()
MaxwellBoltzmannDistribution(cu, temperature_K=300)

dyn = Langevin(cu, 5 * units.fs, temperature_K=300, friction=0.01 / units.fs)

temps = []
def record():
    temps.append(cu.get_kinetic_energy() / (1.5 * units.kB * len(cu)))

dyn.attach(record, interval=10)
dyn.run(2000)

print(f"mean T over last half of run = {np.mean(temps[len(temps) // 2:]):.0f} K")
