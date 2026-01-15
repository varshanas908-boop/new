import numpy as np

productivity = np.array([
    [8, 7, 8, 6, 7, 8, 9, 8, 7, 8],
    [6, 7, 6, 7, 6, 7, 8, 7, 6, 7],
    [9, 8, 9, 8, 9, 9, 8, 9, 8, 9],
    [5, 6, 5, 6, 5, 6, 6, 5, 6, 5],
    [7, 8, 7, 8, 7, 8, 7, 8, 7, 8],
    [8, 9, 8, 9, 8, 9, 8, 9, 8, 9]
])
#1Total hours worked by each employee (row-wise)
total_per_employee = np.sum(productivity, axis=1)
print(total_per_employee)
#2. Calculate the total work hours for each day across all employees.
total_per_day = np.sum(productivity, axis=0)
print(total_per_day)

#3. Find the average working hours per employee.
avg_per_employee = np.mean(productivity, axis=1)
print(avg_per_employee)

#4. Find the average working hours per day.
avg_per_day = np.mean(productivity, axis=0)
print(avg_per_day)

#5. Identify the employee index who worked the maximum total hours.
max_employee = np.argmax(total_per_employee)
print(max_employee)

#6. Identify the employee index who worked the minimum total hours.
min_employee = np.argmin(total_per_employee)
print(min_employee)

#7. Find the day index with the highest total working hours.
max_day = np.argmax(total_per_day)
print(max_day)

#8. Identify employees who are overworked if average hours exceed 8 per day.
overworked_employees = np.where(avg_per_employee > 8)
print(overworked_employees)

#9. Calculate the difference between the most productive and least productive employee.
productivity_difference = np.max(total_per_employee) - np.min(total_per_employee)
print(productivity_difference)
