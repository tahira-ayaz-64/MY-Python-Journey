students = [
    {
        "name": "Sara",
        "age": 21,
        "semester": 5
    },
    {
        "name": "Ali",
        "age": 22,
        "semester": 6
    },
    {
        "name": "Ayesha",
        "age": 20,
        "semester": 4
    },
    {
        "name":"Hina",
        "age":"19",
        "semester":"3"
    }
]

print(students)


            # 2. List of Dictionaries

students = [
    {"name": "Sara", "age": 21},
    {"name": "Ali", "age": 22},
    {"name": "Ayesha", "age": 20}
]

print(students[0])
print(students[0]["name"])
print(students[1]["name"])
print(students[2]["age"])


               # 3. for loop
            

students = [
    {"name": "Sara", "age": 21},
    {"name": "Ali", "age": 22},
    {"name": "Ayesha", "age": 20}
]

for student in students:
    print(student)

                 # for name only 

for student in students:
    print(student["name"])

                    # 4: Tuples

subjects = ("Python", "HTML", "CSS", "JavaScript")

print(subjects)
print(subjects[0])
print(subjects[2])

             # 5.len()

subjects = ("Python", "HTML", "CSS", "JavaScript")

print(len(subjects))


             # 6.in

print("Python" in subjects)
print("PHP" in subjects)

         # 7. count() / index()

numbers = (1, 2, 3, 2, 2, 4)

print(numbers.count(2))

print(subjects.index("CSS"))


                 # Sets in Python

fruits = {"Apple", "Banana", "Mango", "Apple"}

print(fruits)

numbers = {10, 20, 30, 20, 10, 40}

print(numbers)

             # 1. add() / remove () /  discard ()

fruits = {"Apple", "Banana", "Mango"}

fruits.add("Orange")

print(fruits)

fruits.remove("Banana")

print(fruits)

fruits.discard("Grapes")

print(fruits)

    # 2. Set Operations

            # Union (|)

A = {1, 2, 3}
B = {3, 4, 5}

print(A | B)

           #  Intersection (&)

print(A & B)

          # Difference (-)

print(A - B)  


            # 3.  for loop

fruits = {"Apple", "Banana", "Mango", "Orange"}

for fruit in fruits:
    print(fruit)