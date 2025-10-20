# -*- coding: utf-8 -*-
"""
Created on Mon Oct  6 16:26:05 2025

@author: Raph

Write a program that simulates a password entry system. 
The correct password is defined as 12345. 
The program should keep asking the user to enter the password until they provide the correct one.

Basic Requirements:
Define the correct password.
Use a while loop to repeatedly ask the user for the password until the correct one is entered.
Output an appropriate message when the correct password is entered.

Optional Requirements:
Modify the program to include a maximum of 5 password attempts. 
If the user enters the wrong password, inform them of the remaining attempts. 
If the maximum number of attempts is reached, inform the user that the authorities have been alerted.
"""

print("Welcome to the American Bank and Trust Company Admin page. You have 5 attempts.") # This string sets the mood for the password entry system (lol)
passwordlol=12345 # This is the password, real complex right?
i=5 # The patented intonation number and the variable holder for the maximum attempts.

while i>=0: # The start of the While Loop, 
    userinput=int(input("Please enter your password.")) # Asks the user to enter their password.
    if userinput==passwordlol: # If whatever the user typed in matches with the password, they go through this nested if.
        print("You have entered your password. You may proceed.") # String confirms they have entered the correct password.
        break # Ends the while loop.
    
    if i==1: # If the user runs out of attempts, they go through this nested if instead.
        print("You have run out of attempts. The authorities have been alerted.") # String alerts the user that they're to be arrested.
        break # Ends the while loop
    
    i-=1 # i=5 --> i=4
    print("You have entered an incorrect password. You have",i,"attempts left.") # String saying how many attempts the user has left.