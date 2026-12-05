
           # LIST 

students = ["Ali", "Sara", "Tahira", "Ahmed", "Ayesha"]

print(students)
print(type(students))

           # List Indexing

subjects =["python", " css", "html", "javascript"];
print(subjects)
print(subjects[0])
print(subjects[3])

            # Negative Indexing


colors = ["Red", "Blue", "Green", "Yellow", "Black"]

print(colors[-1])
print(colors[-3])
print(colors[-5]) 

            # Updating List Elements

fruits = ["Apple", "Banana", "Mango", "Orange"]

fruits[1] = "Strawberry"

print(fruits)

            # append( add new element at end)

languages = [ ]
languages.append("c++")
languages.append("html")
print(languages)

       # insert() – add element at  Specific position

colors = ["Red", "Blue", "Yellow", "Black"]
colors.insert(1,"GREEN")
colors.insert(3,"WHITE")
print(colors)

        # remove() delete specific element  by name /values 

subjects = ["Python", "HTML", "CSS", "JavaScript"]

subjects.remove("HTML")

print(subjects)

         # pop() remove element by index

languages = ["Python", "Java", "C++", "JavaScript"]

removed = languages.pop(2)

print("Removed:", removed)
print("Remaining:", languages)

            # len() count total length of elements 

fruits = ["Apple", "Banana", "Mango", "Orange"]

print(len(fruits))

            # sort() – arrange  List \

marks = [75, 45, 90, 60, 85]

marks.sort()
print(marks)
marks.sort(reverse=True)
print (marks)

               # reverse() 

numbers = [10, 20, 30, 40, 50]

numbers.reverse()

print(numbers)

              # in

languages = ["Python", "Java", "C++", "JavaScript"]

if "Python" in languages:
    print("Python is available")
else:
    print("Python is not available")

                 # for loop

languages = ["Python", "Java", "C++", "JavaScript"]

for language in languages:
    print( " I am learning "+language)

               # List Slicing

numbers = [10, 20, 30, 40, 50, 60]

print(numbers[1:4])
print(numbers[:3])
print(numbers[2:])

                # copy()

fruits = ["Apple", "Banana", "Mango"]

new_fruits = fruits.copy()

new_fruits.append("Orange")

print("Original:", fruits)
print("Copied:", new_fruits)