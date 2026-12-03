# Accept a number
n = int(input("Enter a number: "))

# Store multiplication table in a file
with open("table.txt", "w") as file:
    for i in range(1, 11):
        file.write(f"{n} x {i} = {n * i}\n")

print("Multiplication table saved successfully.")

# Display the table
with open("table.txt", "r") as file:
    print(file.read())
