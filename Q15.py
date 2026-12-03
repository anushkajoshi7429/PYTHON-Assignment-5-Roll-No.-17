# Create a file with initial text
with open("sample.txt", "w") as file:
    file.write("Hello Python!\n")

# Append additional text
with open("sample.txt", "a") as file:
    file.write("Welcome to File Handling.")

print("Text appended successfully.")

# Display file contents
with open("sample.txt", "r") as file:
    print(file.read())
