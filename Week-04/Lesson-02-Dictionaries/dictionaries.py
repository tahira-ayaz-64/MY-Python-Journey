student = {
    "name": "Tahira",
    "age": 20,
    "semester": 5,
    "university": "MUST"
}

print(student)

           # Accessing Dictionary Values

student = {
    "name": "Tahira",
    "age": 20,
    "semester": 5,
    "university": "MUST"
}

print(student["name"])
print(student["age"])

# get() method 

print(student.get("semester"))

            #  add new key 

student = {
    "name": "Sara",
    "age": 21,
    "semester": 5
}
student["city"] = "Muzaffarabad"
student["skills"]= "html"
print(student)

           # update Existing value 

student = {
    "name": "Sara",
    "age": 21,
    "semester": 5
}

student["age"] = 22

print(student)

           # pop()

student = {
    "name": "Sara",
    "age": 21,
    "semester": 5
}

student.pop("age")

print(student)


     # keys(), values() and items()

student = {
    "name": "Sara",
    "age": 21,
    "semester": 5
}

print(student.keys())

print(student.values())

print(student.items())


        # in 

student = {
    "name": "Sara",
    "age": 21,
    "semester": 5
}

print("name" in student)
print("city" in student)

                # for loop

student = {
    "name": "Sara",
    "age": 21,
    "semester": 5
}

for key in student:
    print(key)
    
for key, value in student.items():
    print(key, ":", value)