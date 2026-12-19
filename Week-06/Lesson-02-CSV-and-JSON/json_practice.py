import json

# Create students list
students = [
    {
        "name": "Tahira",
        "age": 20,
        "course": "Python"
    },
    {
        "name": "Sara",
        "age": 21,
        "course": "HTML"
    }
]

# Save data in JSON file
with open("student.json", "w") as file:
    json.dump(students, file, indent=4)

# Read JSON file
with open("student.json", "r") as file:
    data = json.load(file)

# Add new student
new_student = {
    "name": "Ali",
    "age": 22,
    "course": "JavaScript"
}

data.append(new_student)

# Save updated data
with open("student.json", "w") as file:
    json.dump(data, file, indent=4)

print("New student added successfully!")

# Display all students
for student in data:
    print(student)


                 # json.dumps()


    import json

student = {
    "name": "Tahira",
    "age": 20
}

# Convert dictionary into JSON string

data = json.dumps(student, indent=4)

print(data)
print(type(data))



import json

json_data = '{"name": "Tahira", "age": 20, "course": "Python"}'

# Convert JSON string into Python dictionary
student = json.loads(json_data)

print(student)
print(type(student))

# Access values
print("Name:", student["name"])
print("Age:", student["age"])
print("Course:", student["course"])
