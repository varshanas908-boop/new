import numpy as np

prices =np.array([100,120,450,75])
discount_prices=prices-10
print(discount_prices)

new_prices=prices+10
print(new_prices)

arr1=np.array([[1,2],
              [3,4]])
arr2=np.array([[10,11],
              [12,13]])
print(arr1+arr2)

arr1=np.array([[1,2],
               [3,4]
              ])
arr2=np.array([[10,11]])
print(arr1+arr2)