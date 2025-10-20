# -*- coding: utf-8 -*-
"""
Created on Fri Oct 17 17:38:47 2025

@author: Raph

In this exercise, you'll create a program that stores and prints your name, hometown, and age to the console using a Python dictionary.

Steps:
Store the information (name, hometown, and age) as key-value pairs in a dictionary.
Print the values on separate lines using a single print() statement.
Use variables with appropriate data types for each piece of information.
Advanced Requirements:
Have the user input their name, hometown, and age instead of hardcoding the values. 
Try giving both your first and second name when asked for your name. What happens? How can you handle multiple words in Python?
#Should be fine, Spyder can values can handle multiple words from testing.
Test the program by entering a string value for age (e.g., "twenty"). What happens? How can you prevent this issue?
#All good over here.
"""

#What we need for this task is input name, hometown, and age.
print("Hello! I'd like you to input your name, hometown, and age into this 'online' dictionary of mine.")

Name=input("What is your name?") #Asks for the name
Hometown=input("What is your hometown?") #Asks for the hometown

while True: #Puts the user in a loop.
    AgeInput=(input("What is your age?")) #Asks for the age
    try:
        Age=int(AgeInput)
        break #Breaks the loop when the value is an integer.
    
    except ValueError: #This part is to prevent ValueError from happening. In case the user tries to put in a string value for their age.
        print(f"Uhm, I don't \x1B[3manyone's\x1B[0m age is in letters. Please try again.") #Lets the user know that their input isn't valid.

#Stores the key-value pairs, the values are whatever the user types in.
PersonalDetails={"name":Name, "hometown":Hometown, "age":Age}

print("Alright so...")
for keys, values in PersonalDetails.items(): #Prints out the values, with each one on separate lines.
    print(f"Your {keys} is {values}.")
print("Okay, got it all written down. Thank you for your time!") #Marks the end of the program!