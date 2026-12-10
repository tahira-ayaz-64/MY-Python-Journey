def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def main():
    print(add(10, 5))
    print(subtract(10, 5))


main()


# Function to calculate square
def square(number):
    return number * number


# Function to calculate cube
def cube(number):
    return number * number * number


# Main function
def main():
    num = 5

    print("Square:", square(num))
    print("Cube:", cube(num))


# Call main function
main()

                    # 2.  Assert Testing


def add(a, b):
    return a + b


assert add(5, 5) == 10
assert add(3, 2) == 5

assert square(4) == 16
assert square(5) == 25

assert cube(2) == 8
assert cube(3) == 27

print("All tests passed!")