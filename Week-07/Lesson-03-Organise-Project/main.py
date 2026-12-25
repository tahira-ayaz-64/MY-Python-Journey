
# main.py

# Import functions and data from other files
from student import display_student, marks
from calculator import calculate_total, calculate_average

# Display student information
print("===== STUDENT MANAGEMENT SYSTEM =====")

display_student()

# Calculate and display marks
total = calculate_total(marks)
average = calculate_average(marks)

print("\n===== MARKS RESULT =====")
print("Total Marks:", total)
print("Average Marks:", average)
