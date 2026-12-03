# Open file in write and read mode
file = open("sample.txt", "w+")

# Write data into file
file.write("Hello Python!")

# Move pointer to beginning
file.seek(0)

# Read file contents
print("File Contents:")
print(file.read())

file.close()
