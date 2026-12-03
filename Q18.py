# Accept student details
name = input("Enter student name: ")
roll = input("Enter roll number: ")
marks = input("Enter marks: ")

# Write details into a file
with open("student.txt", "w") as file:
    file.write("Name: " + name + "\n")
    file.write("Roll Number: " + roll + "\n")
    file.write("Marks: " + marks)

print("Student details saved successfully.")
