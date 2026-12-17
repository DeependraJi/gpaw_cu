from ase.build import bulk 
from ase.io import write
#Silicon: diamond structure, a is about 5.43 A (approximate)

si = bulk( 'Si', 'diamond', a=5.43 )
print(len(si), si.get_volume())
write('si.xyz', si)

