# Store first 100 natural numbers
with open("numbers.txt", "w") as file:
    for i in range(1, 101):
        file.write(str(i) + "\n")

print("First 100 natural numbers saved successfully.")

# Display file contents
with open("numbers.txt", "r") as file:
    print(file.read())
