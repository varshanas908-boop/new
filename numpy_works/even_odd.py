import numpy as np
array=np.array([2,3,4,5,6,7,8])
#[even,odd]
print(np.where(array%2==0,"even","odd"))
