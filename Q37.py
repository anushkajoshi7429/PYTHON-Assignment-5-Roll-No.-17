# Create a text file
with open("sample.txt", "w") as file:
    file.write("Python is easy\n")
    file.write("Java is popular\n")
    file.write("Programming is fun\n")

# Read file contents
with open("sample.txt", "r") as file:
    for line in file:
        if line.startswith("P"):
            print(line.strip())
