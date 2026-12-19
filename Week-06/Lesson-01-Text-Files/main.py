
                # create file 

file = open("student.txt", "w")

file.write("Name: Tahira\n")
file.write("Course: Python\n")
file.write("Week: 06\n")
file.write("University :MUST\n")

file.close()

print("Data saved successfully!")

    # Read file 

file = open("student.txt", "r")

content = file.read()

print(content)

file.close()

           # Append Mode ("a")(add code at the end)

file = open("student.txt", "a")

file.write("Semester: 5th\n")

file.close()

print("New data added successfully!")

              #  with open()

with open("student.txt", "a") as file:
     file.write("Learning: File Handling\n")


             # readline()

with open("student.txt", "r") as file:
    first_line = file.readline()
    print(first_line)
  
           # readlines()
               
with open("student.txt", "r") as file:
    lines = file.readlines()

for line in lines:
        print(line)
print(line.strip())

    
