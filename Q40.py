# Create first file
with open("file1.txt", "w") as file:
    file.write("Hello Python\n")

# Create second file
with open("file2.txt", "w") as file:
    file.write("Welcome to Programming")

# Read both files
with open("file1.txt", "r") as file:
    data1 = file.read()

with open("file2.txt", "r") as file:
    data2 = file.read()

# Merge into third file
with open("file3.txt", "w") as file:
    file.write(data1 + data2)

# Display merged contents
with open("file3.txt", "r") as file:
    print("Merged contents:")
    print(file.read())
