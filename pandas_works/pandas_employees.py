import pandas as pd
employee={"niya":101,"miya":103,"riya":104,"anu":105}
series=pd.Series(employee)
print(series["niya"])
#aggregate function
#sum
#max
#min
#mean
print("total",series.sum())
print("max",series.max())