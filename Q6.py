# Create a text file
with open("sample.txt", "w") as file:
    file.write("Hello Python!")

# Read the file and count characters
with open("sample.txt", "r") as file:
    data = file.read()

count = len(data)

print("Total number of characters:", count)
