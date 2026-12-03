# Create a text file
with open("sample.txt", "w") as file:
    file.write("Hello Python")

# Read the file
with open("sample.txt", "r") as file:
    data = file.read()

# Reverse the contents
reverse_data = data[::-1]

# Write into another file
with open("output.txt", "w") as file:
    file.write(reverse_data)

# Display output
print("Original text:", data)
print("Reversed text:", reverse_data)
