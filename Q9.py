# Create a text file
with open("sample.txt", "w") as file:
    file.write("I love Python.\n")
    file.write("Python is easy to learn.\n")
    file.write("I am learning programming.\n")

# Display lines containing Python
with open("sample.txt", "r") as file:
    for line in file:
        if "Python" in line:
            print(line, end="")
