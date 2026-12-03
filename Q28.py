# Create a text file
with open("sample.txt", "w") as file:
    file.write("Hello Python!")

# Open file in read mode
file = open("sample.txt", "r")

# Change file pointer position
file.seek(6)

print("File pointer position:", file.tell())
print("Remaining content:", file.read())

file.close()
