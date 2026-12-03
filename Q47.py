import os

# Create a file and directory
with open("sample.txt", "w") as file:
    file.write("Hello Python")

os.makedirs("MyFolder", exist_ok=True)

# Check path
path = "sample.txt"

if os.path.isfile(path):
    print("It is a file")
elif os.path.isdir(path):
    print("It is a directory")
else:
    print("Path does not exist")
