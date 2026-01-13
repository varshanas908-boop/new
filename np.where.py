#np.where(condition,truevalue,falsevalue)
import numpy as np
ages=np.array([19,20,17,21,23,15])
print(np.where(ages>=20,"adults","teen"))