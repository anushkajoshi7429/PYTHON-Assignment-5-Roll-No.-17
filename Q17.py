# Create the source file
with open("source.txt", "w") as file:
    file.write("Hello Python!\n")
    file.write("Welcome to File Handling.")

# Copy contents into another file
with open("source.txt", "r") as file:
    data = file.read()

with open("destination.txt", "w") as file:
    file.write(data)

print("File copied successfully.")

# Display destination file contents
with open("destination.txt", "r") as file:
    print(file.read())
