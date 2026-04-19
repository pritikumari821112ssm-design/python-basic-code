# -------------------------------
# SIMPLE FUNCTION
# -------------------------------
def greet():
    print("Hello, Welcome to Python")

greet()

# -------------------------------
# FUNCTION WITH PARAMETER
# -------------------------------
def greet_user(name):
    print("Hello", name)

greet_user("Priti")

# -------------------------------
# FUNCTION WITH RETURN VALUE
# -------------------------------
def add(a, b):
    return a + b

result = add(5, 3)
print("Sum =", result)

# -------------------------------
# MULTIPLICATION FUNCTION
# -------------------------------
def multiply(x, y):
    return x * y

print("Multiplication =", multiply(4, 5))

# -------------------------------
# LAMBDA FUNCTION
# -------------------------------
square = lambda x: x * x
print("Square =", square(6))

# -------------------------------
# FACTORIAL USING FUNCTION
# -------------------------------
def factorial(n):
    fact = 1
    for i in range(1, n+1):
        fact *= i
    return fact

num = int(input("Enter a number: "))
print("Factorial =", factorial(num))