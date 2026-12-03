import os

# Create and write into a file
file = open("sample.txt", "w")
file.write("Hello Python Programming")
file.close()

# Read file contents
file = open("sample.txt", "r")
data = file.read()
print("File contents:", data)

# Close the file
file.close()
print("File closed:", file.closed)

# Delete the file
os.remove("sample.txt")
print("File deleted successfully")
