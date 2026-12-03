# Create a text file
file = open("sample.txt", "w")

lines = [
    "Hello Python!\n",
    "Welcome to File Handling.\n",
    "This is my assignment.\n"
]

file.writelines(lines)

print("Multiple lines written successfully.")

file.close()
