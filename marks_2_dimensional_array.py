import numpy as np

marks = np.array([
    [43, 42, 45, 34, 23],   # vipin
    [23, 45, 45, 34, 37],   # hari
    [37, 38, 39, 40, 45]    # cibin
])

#Display marks of Hari
print(marks[1])
#display maths mark of hari 
print(marks[1, 0])
#display  malayalam marks of all students
print(marks[:, 2])

#display  malayalam marks  and cs of all students
print(marks[:, 2:4])

#display eng & mal marks of hari and cibin
print(marks[1:3, 1:3])
