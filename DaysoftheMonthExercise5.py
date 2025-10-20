# -*- coding: utf-8 -*-
"""
Created on Fri Oct 17 19:02:32 2025

@author: Raph

Write a program that tells a user how many days there are in a specific month. 
Use a dictionary to map the month numbers (1-12) to the number of days in each month.

Instructions:
Create a Dictionary: Define a dictionary where the keys are month numbers and the values are the number of days in those months.
Input Handling: Ask the user to input the month number.
Check and Output: Use an if-else statement to check if the input is valid and print the number of days in the corresponding month.
Advanced Requirement:
Leap Year Adjustment: Modify the program to account for leap years. 
For February, ask the user if the year is a leap year and adjust the number of days accordingly.

January: 31 days
February: 28 days and 29 in every leap year
March: 31 days
April: 30 days
May: 31 days
June: 30 days
July: 31 days
August: 31 days
September: 30 days
October: 31 days
November: 30 days
December: 31 days
"""

#The dictionary has key-value pairs with their month numbers and total amount of days (0 is a filler month [See explanation in list section.]). 
DaysInMonth={0:0,1:31,2:28,3:31,4:30,5:31,6:30,7:31,8:31,9:30,10:31,11:30,12:31}

#The list holds all the month names, the string on index value 0 has been set to "FillerMonth" just to put every month in their correct positions.
MonthName=["FillerMonth","January","February","March","April","May","June","July","August","September","October","November","December"]
print("Hello, I'm the program that tells people how many days there are in a specific month!")

while True: #Puts the user in a loop.
    #Asks the user to input a number from 1-12. Uses this number to call for a key within the dictionary and a position within the list.
    Month=int(input("Now, tell me which month you want to know amount of days of (1-12): "))
    
    #If Month = 1, then MonthName[1] & DaysInMonth[1] = "For January, there are 31 days."
    if Month>0 and Month<=12: #An if cond. that checks if the number is greater than 0 and less than/equal to 12.
        print("Yo, that valid, so...")
        if Month==2: #If the number is 2, enters a nested if.
            LeapOrNot=input("Wait, is it on a leap year? (Yes/No)") #Asks the user if it's a leap year.
            if LeapOrNot.capitalize()=="Yes": #Another nested if, I don't think this is code-efficient... If it's "Yes", goes through this slice.
                DaysInMonth[2]=29 #Changes the value for february from 28 to 29.
                print(f"Alright, then for {MonthName[Month]}, there are {DaysInMonth[Month]} days.") #Prints the month name and the days within the month.
                break
            else: # If it's "No" or any other answer, continues on without changing any values.
                print("Oh alright, so...") 
        print(f"For {MonthName[Month]}, there are {DaysInMonth[Month]} days.") #Prints the month name and the days within the month.
        break
    else:
        print("Yo, that ain't valid") #Tells the user that their value isn't valid.