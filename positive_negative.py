import numpy as np
array=np.array([-1,2,3,-1,5,-6])
#[-ve,+ve]
print(np.where(array>0,"+ve","-ve"))