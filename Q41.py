import os

# Create a file
with open("sample.txt", "w") as file:
    file.write("Hello Python")

# Check whether file exists
if os.path.isfile("sample.txt"):
    print("File exists")
else:
    print("File does not exist")
