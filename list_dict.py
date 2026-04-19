# -------------------------------
# LIST EXAMPLE
# -------------------------------
fruits = ["apple", "banana", "mango"]

print("Fruits List:", fruits)

# Access element
print("First fruit:", fruits[0])

# Add element
fruits.append("orange")
print("After adding:", fruits)

# Remove element
fruits.remove("banana")
print("After removing:", fruits)

# Loop through list
print("\nLooping through list:")
for fruit in fruits:
    print(fruit)

# -------------------------------
# LIST OF NUMBERS
# -------------------------------
numbers = [10, 20, 30, 40, 50]

print("\nNumbers:", numbers)
print("Sum:", sum(numbers))
print("Max:", max(numbers))
print("Min:", min(numbers))

# -------------------------------
# DICTIONARY EXAMPLE
# -------------------------------
student = {
    "name": "Priti",
    "age": 20,
    "course": "BCA"
}

print("\nStudent Dictionary:", student)

# Access value
print("Name:", student["name"])

# Add new key
student["city"] = "Patna"
print("After adding city:", student)

# Loop through dictionary
print("\nDictionary items:")
for key, value in student.items():
    print(key, ":", value)