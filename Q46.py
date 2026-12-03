import os

# Create a directory
os.makedirs("MyFolder", exist_ok=True)

# Create files inside the directory
with open("MyFolder/file1.txt", "w") as f:
    f.write("Hello")

with open("MyFolder/file2.txt", "w") as f:
    f.write("Python")

# Display all filenames
print("Files in directory:")

for filename in os.listdir("MyFolder"):
    print(filename)
