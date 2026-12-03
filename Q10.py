# Create a text file
with open("sample.txt", "w") as file:
    file.write("Hello Python!\n")
    file.write("Welcome to File Handling.\n")
    file.write("This is my assignment.\n")

# Read and display lines in reverse order
with open("sample.txt", "r") as file:
    lines = file.readlines()

print("File contents in reverse order:")

for line in reversed(lines):
    print(line, end="")
