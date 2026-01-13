import numpy as np
#np.loadtxt(file_path,delimeter=,skip_rows)
data=np.loadtxt("file_works\\online_orders.csv",delimiter=",",skiprows=1,dtype="str")
# Shape
print("Shape:", data.shape)
# Total number of orders
print("Total Orders:", data.shape[0])
# Average unit price (index 4)
print("Average Unit Price:", data[:, 4].astype(float).mean())
# Revenue per order
qty = data[:, 3].astype(int)
price = data[:, 4].astype(float)
discount = data[:, 5].astype(float)
revenue = qty * price * (1 - discount/100)
print("Revenue per order:", revenue)
# Orders with delivery days > 5
delivery_days = data[:, 6].astype(int)
late_orders = data[delivery_days > 5]
print("Late orders:", late_orders)
# Returned vs Non-returned
returned = np.sum(data[:, 7] == "Yes")
not_returned = np.sum(data[:, 7] == "No")
print("Returned:", returned)
print("Not Returned:", not_returned)
# Average discount per product category
discounts = data[:, 5].astype(float)
# Get categories and inverse index
categories, index= np.unique(data[:, 2], return_inverse=True)
# Average discount per category
avg_discount = np.bincount(index, discounts) / np.bincount(index)
print(categories)
print(avg_discount)
# Delivery speed
delivery_speed = np.where(data[:, 6].astype(int) <= 3, "Fast", "Normal")
print("Delivery Speed:", delivery_speed)
