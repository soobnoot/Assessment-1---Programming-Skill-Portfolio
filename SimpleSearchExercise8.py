# -*- coding: utf-8 -*-
"""
Created on Fri Oct 17 18:27:36 2025

@author: Raph

Write a program that searches for a specific string within a list of strings. 
The list is initialized with specific names ("Jake", "Zac", "Ian", "Ron", "Sam", "Dave"). , and your task is to search for "Sam".

Optional Requirements:
Allow the user to input the search term instead of using a predefined value.
Implement the search functionality based on user input.
"""

ListOfNames=["Jake", "Zac", "Ian", "Ron", "Sam", "Dave"] #The list of names, our task now is to search for "Sam".
ValuesForNames={"Jake":0,"Zac":1, "Ian":2, "Ron":3, "Sam":4, "Dave":5} #A dictionary for the names, assigned with their values in the list.
print(f"Welcome to the Offline Database of names, here we have {ListOfNames}")
print("Now, who are you searching for exactly?")
print("[Remember. You're looking for some guy whose name starts with the letter 'S', it's really important.]") #A reminder as for who we're searching for.

while True: #Makes the user enter a while loop.
    try:
        Search=input("Please enter here: ") #We are searching for Sam, which is position 4 on the index
        Search=Search.capitalize() #Capitalizes the user's input. sam = Sam.
        Looking=ValuesForNames[Search] #ValuesForNames[Sam] = 4, ValuesForNames[dave] = 5
        if Looking >= 0 or Looking <= 5: #If the value ranges from 0-5, enters this If
            if Looking == 4: #If Looking == 4, enter this nested if.
                print(f"Alright, I'll call {ListOfNames[Looking]} over and tell him that you're looking for them.") #ValuesForNames[Sam] = 4.
                print("[You feel like you've called the right person.]")
                break #Ends the interaction for value 4.
                
            print(f"Alright, I'll call {ListOfNames[Looking]} over and tell him that you're looking for them.") #ValuesForNames[Jake] = 0
            print("[You feel like you weren't supposed to call for this person.]")
            break #Ends the interaction for values 0-5 (except 4).
        
    except KeyError: #In case the user tries to input a name aside from the ones shown, this'll prevent any errors popping up and will instead give them this message.
        print("Sorry, we don't have that name in our database. Please search again.")
        print("[You feel ashamed.]")