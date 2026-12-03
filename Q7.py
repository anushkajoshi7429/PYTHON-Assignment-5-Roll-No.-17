# Create a text file
with open("sample.txt", "w") as file:
    file.write("Hello Python!\n")
    file.write("Welcome to File Handling.\n")
    file.write("This is my assignment.\n")

# Count total lines
with open("sample.txt", "r") as file:
    lines = file.readlines()

print("Total number of lines:", len(lines))
