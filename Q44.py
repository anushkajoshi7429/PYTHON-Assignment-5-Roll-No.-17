import os

# Create a file
with open("sample.txt", "w") as file:
    file.write("Hello Python")

# Delete the file
os.remove("sample.txt")

print("File deleted successfully")
