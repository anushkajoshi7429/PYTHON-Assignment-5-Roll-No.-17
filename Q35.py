# Create a text file
with open("sample.txt", "w") as file:
    file.write("Python is an easy programming language.")

# Read file contents
with open("sample.txt", "r") as file:
    data = file.read()

word = "Python"

# Search for the word
if word in data.split():
    print("Word found in the file")
else:
    print("Word not found in the file")
