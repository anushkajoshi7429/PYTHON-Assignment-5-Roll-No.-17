# Create a text file
with open("sample.txt", "w") as file:
    file.write("Python is easy. Python is powerful.")

# Read file contents
with open("sample.txt", "r") as file:
    data = file.read()

word = "Python"

# Count occurrences
count = data.split().count(word)

print("Occurrences of", word, ":", count)
