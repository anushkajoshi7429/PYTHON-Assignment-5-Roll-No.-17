import os

# Create a file
with open("old.txt", "w") as file:
    file.write("Hello Python")

# Rename the file
os.rename("old.txt", "new.txt")

print("File renamed successfully")
