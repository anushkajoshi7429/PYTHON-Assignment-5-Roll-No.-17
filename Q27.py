# Create a text file
with open("sample.txt", "w") as file:
    file.write("Hello Python!")

# Open file in read mode
file = open("sample.txt", "r")

print("Initial position:", file.tell())

file.read(5)
print("Position after reading 5 characters:", file.tell())

file.read()
print("Final position:", file.tell())

file.close()
