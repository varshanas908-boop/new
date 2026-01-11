import numpy as np
#1 Extract the 3rd element
arr = np.array([3, 6, 9, 12, 15, 18])
arr[2]
print(arr)
#2 Extract elements from index 2 to 4
arr = np.array([5, 10, 15, 20, 25, 30])
arr[2:5]
print(arr)

#3 Extract all even-indexed elements
arr = np.array([2, 4, 6, 8, 10, 12])
arr[::2]
print(arr)

#4 Select elements greater than 30
arr = np.array([11, 22, 33, 44, 55])
arr[arr > 30]
print(arr)

#5 Replace all numbers greater than 20 with -1
arr = np.array([7, 14, 21, 28, 35])
arr[arr > 20] = -1
arr
print(arr)

#6 Pick elements at positions [0, 2, 4]
arr = np.array([1, 2, 3, 4, 5])
arr[[0, 2, 4]]

#7 Multiply every element by 2 (broadcasting)
arr = np.array([10, 20, 30, 40])
arr * 2
print(arr)

#8 Reverse the array (advanced indexing)
arr = np.array([100, 200, 300, 400, 500])
arr[::-1]
print(arr)

#9 Extract the first row
arr = np.array([[1, 2, 3],
                [4, 5, 6],
                [7, 8, 9]])
arr[0]
print(arr)

#10 Extract the last column
arr[:, -1]
print(arr)
