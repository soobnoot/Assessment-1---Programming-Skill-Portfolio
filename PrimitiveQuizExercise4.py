"""
In this exercise, you'll create a simple program that asks the user a question, evaluates their answer, and provides feedback.

Steps:
Write a program that asks the user "What is the capital of France?" and waits for their response.
If the user's answer is correct (i.e., "Paris"), the program should print a message saying the answer is correct.
If the answer is incorrect, the program should print a message saying the answer is wrong.

Advanced Requirements:
Ignore Capitalization: Modify your program to accept answers regardless of the capitalization (e.g., "paris", "Paris", and "PaRis" should all be considered correct). 
Multiple Questions: Extend the program into a quiz that asks for the capitals of 10 European countries. Provide feedback for each question.
"""

#The European countries will be: France, Portugal, Netherlands, Poland, Greece, Sweden, Georgia, Austria, Ireland, Romania

print("Hello! Feast your eyes on my totally awesome and original quiz!\nBasically, I'll be asking for the capital of some European countries and you'll have to type out the right answer.\nGet them wrong and you'll have to try again! Does that sound any good? Okay! So...")

while True: # Keeps the user in a loop, only letting them leave if they get the correct answer.
    userinput=input("What is the capital of France? ") # Asks the question and asks the user for an input.
    if userinput.capitalize()=="Paris": # The answer here is "Paris". The .capitalize() addon takes the user input, capitalizes the first letter, and lowercases the rest; making any answer regardless of capitalization possible.
        print("Correct! Moving on...") 
        break # Exits the loop since the answer was correct.
    else:
        print("Wrong answer, please try again.") # Prints that you got the answer wrong.

while True:
    userinput=input("What is the capital of Portugal? ")
    if userinput.capitalize()=="Lisbon":
        print("Correct! Moving on...")
        break
    else:
        print("Wrong answer, please try again.")
        
while True:
    userinput=input("What is the capital of the Netherlands? ")
    if userinput.capitalize()=="Amsterdam":
        print("Correct! Moving on...")
        break
    else:
        print("Wrong answer, please try again.")
    
while True:
    userinput=input("What is the capital of Poland? ")
    if userinput.capitalize()=="Warsaw":
        print("Correct! Moving on...")
        break
    else:
        print("Wrong answer, please try again.")
    
while True:
    userinput=input("What is the capital of Greece? ")
    if userinput.capitalize()=="Athens":
        print("Correct! Moving on...")
        break
    else:
        print("Wrong answer, please try again.")
    
while True:
    userinput=input("What is the capital of Sweden? ")
    if userinput.capitalize()=="Stockholm":
        print("Correct! Moving on...")
        break
    else:
        print("Wrong answer, please try again.")

while True:
    userinput=input("What is the capital of Georgia? ")
    if userinput.capitalize()=="Tbilisi":
        print("Correct! Moving on...")
        break
    else:
        print("Wrong answer, please try again.")
        
while True:
    userinput=input("What is the capital of Austria? ")
    if userinput.capitalize()=="Vienna":
        print("Correct! Moving on...")
        break
    else:
        print("Wrong answer, please try again.")
    
while True:
    userinput=input("What is the capital of Ireland? ")
    if userinput.capitalize()=="Dublin":
        print("Correct! Moving on...")
        break
    else:
        print("Wrong answer, please try again.")

while True:
    userinput=input("What is the capital of Romania? ")
    if userinput.capitalize()=="Bucharest":
        print("Correct! Moving on...")
        break
    else:
        print("Wrong answer, please try again.")
        
print("And that's all the European countries I had! Congratulations on passing!") # The end of the overall quiz.