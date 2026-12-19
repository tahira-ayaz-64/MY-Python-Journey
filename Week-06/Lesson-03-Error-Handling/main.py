
                 # Error Handling 

try:
    number = int(input("Enter a number: "))
    print("Your number is:", number)

except ValueError:
    print("Invalid input! Please enter a number.")


try:
    number = int(input("Enter a number: "))
    result = 100 / number
    print("Result:", result)

except ValueError:
    print("Please enter numbers only!")

except ZeroDivisionError:
    print("Number cannot be zero!")

             # else with try-except

try:
    number = int(input("Enter a number: "))

except ValueError:
    print("Invalid input! Please enter a number.")

else:
    print("Your number is:", number)
    print("Program executed successfully!")


            # finally in Python


try:
    number = int(input("Enter a number: "))
    print("Your number is:", number)

except ValueError:
    print("Invalid input! Please enter a number.")

finally:
    print("Program execution completed!")