# Create a text file
with open("sample.txt", "w") as file:
    file.write("Hello123@Python!")

# Read file contents
with open("sample.txt", "r") as file:
    data = file.read()

digits = 0
special = 0

for ch in data:
    if ch.isdigit():
        digits += 1
    elif not ch.isalnum() and not ch.isspace():
        special += 1

print("Total digits:", digits)
print("Special characters:", special)
