import numpy as np 
# Extract the first row
arr = np.array([[1, 2, 3],
                [4, 5, 6],
                [7, 8, 9]])
arr[0]
print(arr)
#Extract the last column
arr[:, -1]
print(arr)

# Select elements greater than 10
arr = np.array([[2, 4, 6],
                [8, 10, 12],
                [14, 16, 18]])
arr[arr > 10]
print(arr)

#Advanced indexing (diagonal elements)
arr[[0, 1, 2], [0, 1, 2]]
print(arr)

#Multiply every element by 5 (broadcasting)
arr = np.array([[1, 2],
                [3, 4],
                [5, 6]])
arr * 5
print(arr)

# Extract subarray [[3,4],[7,8]]
arr = np.array([[1, 2, 3, 4],
                [5, 6, 7, 8],
                [9, 10, 11, 12]])
arr[0:2, 2:4]
print(arr)

# Multiply only the first column by 10
arr = np.array([[2, 4],
                [6, 8],
                [10, 12]])

arr[:, 0] *= 10
arr
print(arr)
