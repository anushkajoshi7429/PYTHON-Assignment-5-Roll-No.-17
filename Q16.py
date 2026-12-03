# Write mode
file = open("sample.txt", "w")
file.write("Hello Python!\n")
file.close()

# Append mode
file = open("sample.txt", "a")
file.write("Welcome to File Handling.\n")
file.close()

# Display file contents
file = open("sample.txt", "r")
print(file.read())
file.close()
