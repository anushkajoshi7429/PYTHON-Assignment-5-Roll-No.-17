# Open file in write mode
file = open("sample.txt", "w")

file.write("Hello Python!\n")
file.write("This is write mode.")

print("Data written successfully.")

file.close()

# Display file contents
file = open("sample.txt", "r")
print(file.read())
file.close()
