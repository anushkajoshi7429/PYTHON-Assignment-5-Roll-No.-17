import os

# Create a text file
with open("old.txt", "w") as file:
    file.write("Hello Python Programming")

# Rename the file
os.rename("old.txt", "new.txt")

# Display file contents
with open("new.txt", "r") as file:
    data = file.read()

print("File renamed successfully")
print("File contents:", data)
