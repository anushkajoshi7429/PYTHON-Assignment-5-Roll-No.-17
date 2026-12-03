# Create a text file
with open("sample.txt", "w") as file:
    file.write("hello python programming")

# Read the file
with open("sample.txt", "r") as file:
    data = file.read()

# Convert into uppercase
data = data.upper()

# Write into another file
with open("output.txt", "w") as file:
    file.write(data)

# Display output
print("Converted text:")
print(data)
