import pandas as pd

students={
          "name":["adhnan","adhil","rizen","rafi","jibin"],
          
          "age":[23,21,25,24,22],
         
          "course":["ds","dj","ds","st","ds"]
          
          }
df=pd.DataFrame(students)

#print(df)
#print(df["course"])
#print(df[["name","age"]])