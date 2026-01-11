productivity = np.array([
    [8, 7, 8, 6, 7, 8, 9, 8, 7, 8],
    [6, 7, 6, 7, 6, 7, 8, 7, 6, 7],
    [9, 8, 9, 8, 9, 9, 8, 9, 8, 9],
    [5, 6, 5, 6, 5, 6, 6, 5, 6, 5],
    [7, 8, 7, 8, 7, 8, 7, 8, 7, 8],
    [8, 9, 8, 9, 8, 9, 8, 9, 8, 9]
])
import numpy as np
productivity=np.array([
#temp 1 2 3 4 5 6 7 8 9 10
     [8,7,8,6,7,8,9,8,7,8],#monday
     [6,7,6,7,8,7,8,7,6,7],#tuesday
     [9,8,9,8,8,8,8,7,8,8],#wed
     [7,8,7,8,7,8,7,8,7,8],#thur
     [8,9,8,9,8,8,9,8,9,9]#fri

])
#print(productivity[productivity<8])
#working hours between 5 to 7
#print(productivity[(productivity>=5) &(productivity<=7)])
first_employee_working_hrs=productivity[:,0]

#print (first_employee_working_hrs[first_employee_working_hrs<8])
#last two employee working hours <7

last_two_employee_working_hrs=productivity[:,]
#print(last_two_employee_working_hrs)
#< 8=0
productivity[productivity<8]=0
print(productivity)
first_emp_working_hrs=productivity[:,0]
print(first_emp_working_hrs[first_emp_working_hrs<8])