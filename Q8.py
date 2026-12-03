# Create a text file
with open("sample.txt", "w") as file:
    file.write("Hello Python Welcome to File Handling")

# Read the file and count words
with open("sample.txt", "r") as file:
    data = file.read()

words = data.split()

print("Total number of words:", len(words))
