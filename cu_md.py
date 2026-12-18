from ase.build import bulk
from ase.calculators.emt import EMT
from ase.md.velocitydistribution import MaxwellBoltzmannDistribution
from ase.md.verlet import VelocityVerlet
from ase import units

cu = bulk('Cu', 'fcc', a=3.61, cubic=True) * (4, 4, 4)   # 256 atoms
cu.calc = EMT()
MaxwellBoltzmannDistribution(cu, temperature_K=300)

dyn = VelocityVerlet(cu, timestep=5 * units.fs)

def report():
    epot = cu.get_potential_energy() / len(cu)
    ekin = cu.get_kinetic_energy() / len(cu)
    print(f"Epot = {epot:.4f}  Ekin = {ekin:.4f}  "
          f"T = {ekin / (1.5 * units.kB):.0f} K  Etot = {epot + ekin:.4f}")

dyn.attach(report, interval=100)
dyn.run(2000)
