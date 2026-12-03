import os

# Create a file
with open("sample.txt", "w") as file:
    file.write("Hello Python Programming")

# Display file information
print("File name:", os.path.basename("sample.txt"))
print("File size:", os.path.getsize("sample.txt"), "bytes")
print("Absolute path:", os.path.abspath("sample.txt"))
print("File exists:", os.path.exists("sample.txt"))
