# Create a text file
with open("sample.txt", "w") as file:
    file.write("Hello Python!\n")

# Open file in append mode
file = open("sample.txt", "a")

file.write("Welcome to File Handling.")

print("Data appended successfully.")

file.close()

# Display file contents
file = open("sample.txt", "r")
print(file.read())
file.close()
