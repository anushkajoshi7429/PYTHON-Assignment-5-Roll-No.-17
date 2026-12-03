import os

# Create a file
with open("sample.txt", "w") as file:
    file.write("Hello Python")

# Check whether file exists
if os.path.exists("sample.txt"):
    print("File exists")

    # Display file size
    print("File size:", os.path.getsize("sample.txt"), "bytes")
else:
    print("File does not exist")
