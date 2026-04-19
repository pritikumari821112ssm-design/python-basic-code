# -------------------------------
# 1. Hello World
# -------------------------------
print("Hello, Python!")

# -------------------------------
# 2. Variables & Data Types
# -------------------------------
name = "Priti Kumari"
age = 20
height = 5.2
is_student = True

print("Name:", name)
print("Age:", age)
print("Height:", height)
print("Student:", is_student)

# -------------------------------
# 3. User Input
# -------------------------------
user_name = input("Enter your name: ")
print("Hello", user_name)

# -------------------------------
# 4. Type Casting
# -------------------------------
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
print("Sum =", num1 + num2)

# -------------------------------
# 5. If-Else Condition
# -------------------------------
age = int(input("Enter your age: "))

if age >= 18:
    print("You can vote")
else:
    print("You cannot vote")

# -------------------------------
# 6. For Loop
# -------------------------------
for i in range(1, 6):
    print("For Loop:", i)

# -------------------------------
# 7. While Loop
# -------------------------------
i = 1
while i <= 5:
    print("While Loop:", i)
    i += 1

# -------------------------------
# 8. List
# -------------------------------
fruits = ["apple", "banana", "mango"]
print("Fruits:", fruits)

for fruit in fruits:
    print(fruit)

# -------------------------------
# 9. Tuple
# -------------------------------
numbers = (1, 2, 3)
print("Tuple:", numbers)

# -------------------------------
# 10. Dictionary
# -------------------------------
student = {
    "name": "Priti",
    "age": 20,
    "course": "BCA"
}

print("Student Info:", student)
print("Name:", student["name"])

# -------------------------------
# 11. Set
# -------------------------------
unique_numbers = {1, 2, 3, 3, 4}
print("Set:", unique_numbers)

# -------------------------------
# 12. Functions
# -------------------------------
def greet(name):
    print("Hello", name)

greet("Priti")

# -------------------------------
# 13. Function with Return
# -------------------------------
def add(a, b):
    return a + b

result = add(5, 3)
print("Result:", result)

# -------------------------------
# 14. Lambda Function
# -------------------------------
square = lambda x: x * x
print("Square:", square(4))

# -------------------------------
# 15. Simple Calculator
# -------------------------------
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Add:", a + b)
print("Sub:", a - b)
print("Mul:", a * b)
print("Div:", a / b)

# -------------------------------
# 16. File Handling (Write)
# -------------------------------
file = open("demo.txt", "w")
file.write("Hello Python File")
file.close()

# -------------------------------
# 17. File Handling (Read)
# -------------------------------
file = open("demo.txt", "r")
print(file.read())
file.close()