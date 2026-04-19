# -------------------------------
# STRING BASIC
# -------------------------------
text = "Hello Python"

print("Original String:", text)

# -------------------------------
# STRING LENGTH
# -------------------------------
print("Length:", len(text))

# -------------------------------
# STRING SLICING
# -------------------------------
print("First 5 characters:", text[0:5])
print("Last part:", text[6:])

# -------------------------------
# STRING METHODS
# -------------------------------
print("Uppercase:", text.upper())
print("Lowercase:", text.lower())
print("Replace:", text.replace("Python", "World"))

# -------------------------------
# CHECK SUBSTRING
# -------------------------------
print("Is 'Python' in string?", "Python" in text)

# -------------------------------
# STRING CONCATENATION
# -------------------------------
name = "Priti"
greeting = "Hello " + name
print(greeting)

# -------------------------------
# LOOP THROUGH STRING
# -------------------------------
print("\nCharacters in string:")
for char in text:
    print(char)

# -------------------------------
# REVERSE STRING
# -------------------------------
print("\nReversed String:", text[::-1])