# Create a text file
file = open("sample.txt", "w")

file.write("Hello Python!")

# Close the file
file.close()

# Check whether file is closed
print("Is file closed?", file.closed)
