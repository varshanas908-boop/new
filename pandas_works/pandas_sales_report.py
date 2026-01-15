import pandas as pd
sales_report = [
    {"date": "2026-01-01", "product": "Laptop", "category": "Electronics", "quantity": 2, "price": 55000, "salesperson": "Anil"},
    {"date": "2026-01-01", "product": "Mouse", "category": "Electronics", "quantity": 5, "price": 500, "salesperson": "Meera"},
    {"date": "2026-01-02", "product": "Chair", "category": "Furniture", "quantity": None, "price": 3500, "salesperson": "Rahul"},
    {"date": "2026-01-02", "product": "Desk", "category": "Furniture", "quantity": 1, "price": None, "salesperson": "Rahul"},
    {"date": "2026-01-03", "product": "Pen", "category": "Stationery", "quantity": 20, "price": 10, "salesperson": None},
    {"date": "2026-01-03", "product": "Notebook", "category": "Stationery", "quantity": 10, "price": 50, "salesperson": "Anil"},
    {"date": None, "product": "Printer", "category": "Electronics", "quantity": 1, "price": 12000, "salesperson": "Meera"},
    {"date": "2026-01-04", "product": "Monitor", "category": "Electronics", "quantity": 2, "price": None, "salesperson": "Anil"},
    {"date": "2026-01-05", "product": None, "category": "Furniture", "quantity": 1, "price": 8000, "salesperson": "Rahul"},
    {"date": "2026-01-05", "product": "Table Lamp", "category": None, "quantity": 3, "price": 1500, "salesperson": "Meera"}
]

df = pd.DataFrame(sales_report)
print(df.shape)
print(df.head())
print(df.tail())
print("=============info")
print(df.isnull().sum())
most_frequent_date=df["date"].mode()[0]
df["date"].fillna(most_frequent_date,inplace=True)
print(df)
unknown = df[df["product"] == "Unknown"]
df["product"].fillna("Unknown", inplace=True)
print(df)
most_frequent_date=df["category"].mode()[0]
df["category"].fillna(most_frequent_date,inplace=True)
print(df)
print(df.isnull().sum())
average_quantity = df["quantity"].mean()
print(average_quantity)
df["price"].fillna(df["price"].mean(),inplace=True)
print(df.isnull().sum())
print(df["category"].value_counts())
#sales count by sales_person
#category electronics and quantity>2
print(df["salesperson"].value_counts())
print(df[(df["category"]=="Electronics")&(df["quantity"]>2)])
print(df.groupby("category")["price"].sum())
print(df.groupby("category")["quantity"].sum())
#fillna fill null values
#dropna (subset=["columnname"])drop rows
#isnull.sum()=>null count
#groupby ()=>groupby
#values count ()=> return count of unique values
#sort by ()=> to use sorting
print(df.sort_values(by="price",ascending=False))
print(df.loc[2])
print(df.iloc[1])
#costly product 
print(df.iloc[df["price"].idxmax()])
print(df.iloc[df["price"].idxmin()])
df["revenue"]=df["price"]*df["quantity"]
print(df)
#print(df.loc[1["name"]])