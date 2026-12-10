def greet(name):
    print("Hello", name)

greet("Sara")
greet("Ali")

                  # scope in python 

def greet(name="Student"):
    print("Hello", name)

greet("Sara")
greet()

              # Local Variable

def student():
    name = "Sara"
    print(name)

student()


         # Global Variable

    
name = "Tahira"

def student():
    print(name)

student()

     # Docstrings

def add(a, b):
    """This function adds two numbers."""
    return a + b

result = add(10, 20)
print(result)