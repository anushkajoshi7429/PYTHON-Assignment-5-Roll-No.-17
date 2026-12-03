# Create a text file
with open("sample.txt", "w") as file:
    file.write("Hello Python!\n")
    file.write("File handling is easy.")

# Open file in read mode
file = open("sample.txt", "r")

print("File contents:")
print(file.read())

file.close()
