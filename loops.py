# -------------------------------
# FACTORIAL USING LOOP
# -------------------------------
num = int(input("Enter a number to find factorial: "))
factorial = 1
for i in range(1, num + 1):
    factorial *= i
print(f"Factorial of {num} is {factorial}")

# -------------------------------
# LOOP THROUGH DICTIONARY
# -------------------------------
student_grades = {"Alice": 85, "Bob": 92, "Charlie": 78}
print("\nStudent Grades:")
for name, grade in student_grades.items():
    print(f"{name}: {grade}")

# -------------------------------
# BREAK AND CONTINUE EXAMPLE
# -------------------------------
print("\nNumbers from 1 to 10, skipping 5 and stopping at 8:")
for i in range(1, 11):
    if i == 5:
        continue
    if i == 9:
        break
    print(i)