# Create a text file
with open("sample.txt", "w") as file:
    file.write("Hello Python!\n")

# Open file in append and read mode
file = open("sample.txt", "a+")

# Append new data
file.write("Welcome to File Handling.\n")

# Move pointer to beginning
file.seek(0)

# Read file contents
print("File Contents:")
print(file.read())

file.close()
