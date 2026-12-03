# Create a text file
with open("sample.txt", "w") as file:
    file.write("Hello Python!")

# Open file in read mode
file = open("sample.txt", "r")

# Move pointer to position 6
file.seek(6)

# Read file from specified position
print("Content from position 6:")
print(file.read())

file.close()
