# Create a text file
with open("sample.txt", "w") as file:
    file.write("Hello Python Programming")

# Read file contents
with open("sample.txt", "r") as file:
    data = file.read()

upper = 0
lower = 0

for ch in data:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1

print("Uppercase letters:", upper)
print("Lowercase letters:", lower)
