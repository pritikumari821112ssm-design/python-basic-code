# File Handling in Python - Write, Read, and Append

# Write to file
file = open("sample.txt", "w")
file.write("Hello, this is file handling in Python.\n")
file.write("This is second line.")
file.close()

print("Data written to file")

# Read file
file = open("sample.txt", "r")
content = file.read()
print("\nFile Content:")
print(content)
file.close()

# Append to file
file = open("sample.txt", "a")
file.write("\nThis line is appended.")
file.close()

print("\nData appended to file")

# Read again
file = open("sample.txt", "r")
print("\nUpdated File Content:")
print(file.read())
file.close()