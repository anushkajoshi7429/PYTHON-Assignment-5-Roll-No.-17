# Accept text from user
text = input("Enter some text: ")

# Store text in a file
with open("sample.txt", "w") as file:
    file.write(text)

print("Text stored successfully.")
