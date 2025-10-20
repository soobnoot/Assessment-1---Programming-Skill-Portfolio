# Instructions from the exercise.
"""
In this exercise, you will create and work with integer variables, perform arithmetic operations, and print the result to the console.

Steps:
Declare a variable and initialize it with the integer value 8.
Declare a second variable and initialize it with the integer value 10.
Declare a third variable that stores the sum of first two numbers.
Print the value of the sum to the console.
"""

# Requests the user to enter the number 8. The variable stores information, in this case being whatever the user entered (hopefully the number 8).
num8=int(input("Please enter the number 8."))
num10=int(input("Please enter the number 10."))

# Introducing a 3rd variable. Takes our current variables (num8, num10) and adds them together, making their sum the result. 
add=num8+num10

# Prints the string "The sum of these two numbers is" along with the add variable.
print("The sum of these two numbers is",add)