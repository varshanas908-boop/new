import numpy as np
#np.loadtxt(file_path,delimeter=,skip_rows)
data=np.loadtxt("sales_data\\sales.csv",delimiter=",",skiprows=1,dtype="str")
print(data)
#total=(data[:,3].astype("int"))
units_sold=(data[:,3].astype("int"))
print(np.sum(units_sold),"total_units_sold")
#avg unit
#max unit
print(np.max(units_sold),"max_units_sold")
#min unit
print(np.min(units_sold),"min_units_sold")
#avg unit
print("max_unit",np.average(units_sold))
#revenue
revenue=data[:,3].astype("int")*data[:,4].astype("float")
print(revenue)
#total revenue
print("total_revenue",np.sum(revenue))
#units sold >8
#category == electronics
#print(units_sold[units_sold>8])
print(data[data[:,3].astype("int")>8])
print("Electronics",data[data[:,2]=="Electronics"])
#price -100
data[:,4]=data[:,4].astype("int")-100
print("discount",data)
#total revenue of north region
print((data[data[:, -1] == "North"]))
print((data[data[:, -1] == "North"][:, 3].astype(int) *
       data[data[:, -1] == "North"][:, 4].astype(int)).sum())
north= data[:, -1] == "North"
print(north)
units_sold = data[north, 3].astype(int)
price = data[north, 4].astype(int)
total_revenue_north = np.sum(units_sold * price)
print("Total Revenue of North Region:", total_revenue_north)