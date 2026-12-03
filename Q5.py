file = open("sample.txt", "r")

lines = file.readlines()

print("File Contents:")
for line in lines:
    print(line, end="")

file.close()
