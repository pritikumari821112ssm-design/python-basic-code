# -------------------------------
# IF CONDITION
# -------------------------------
age = int(input("Enter your age: "))

if age >= 18:
    print("You can vote")

# -------------------------------
# IF-ELSE CONDITION
# -------------------------------
num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even number")
else:
    print("Odd number")

# -------------------------------
# NESTED IF
# -------------------------------
marks = int(input("Enter your marks: "))

if marks >= 50:
    if marks >= 75:
        print("Distinction")
    else:
        print("Pass")
else:
    print("Fail")