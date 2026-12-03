# Create a text file
with open("sample.txt", "w") as file:
    file.write("Python is a powerful programming language")

# Read file contents
with open("sample.txt", "r") as file:
    data = file.read()

# Find the longest word
words = data.split()
longest = max(words, key=len)

print("Longest word:", longest)
print("Length:", len(longest))
