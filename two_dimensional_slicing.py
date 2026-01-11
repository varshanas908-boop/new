import numpy as np

array=np.array([
    [33,31,27],
    [31,30,29],
    [33,32,34]

])
print(array.ndim)
print(array.size)
print(array.shape)

#fetch 0 th row 
#print (array[0])
#print (array[2])
#

print(array[0])
print(array[2])
#fetching rows from 1 to 2
#syntax arr[row column]

print(array[0:2])

#column slice 

print(array[:,1:3])
print(array[:,0:2])
#column slice 
print(array[:2,1])
print(array[:,1])
#print column and rows values
print(array[::2])
print(array[2,1])
print(array[1:3,1:3])
#display maths mark of hari 
#display  malayalam marks of all students
#display  malayalam marks  and cs of all students
#display eng & mal marks of hari and cibin

