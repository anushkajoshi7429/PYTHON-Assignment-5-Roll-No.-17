# Create a text file
with open("sample.txt", "w") as file:
    file.write("Hello Python Programming")

# Read file contents
with open("sample.txt", "r") as file:
    data = file.read()

# Count vowels
count = 0

for ch in data:
    if ch.lower() in "aeiou":
        count += 1

print("Total number of vowels:", count)
