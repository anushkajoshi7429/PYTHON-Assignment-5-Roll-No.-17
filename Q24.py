# Create a text file
with open("sample.txt", "w") as file:
    file.write("Hello World!")

# Open file in read and write mode
file = open("sample.txt", "r+")

print("Original content:", file.read())

# Move pointer to beginning
file.seek(0)

# Write new content
file.write("Python Rocks")

# Read updated content
file.seek(0)
print("Updated content:", file.read())

file.close()
