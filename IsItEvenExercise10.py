# -*- coding: utf-8 -*-
"""
Created on Mon Oct 20 15:09:40 2025

@author: Raph

Write a program that tests if a value is even or odd. Follow the instructions outlined below:

Instructions:
The program should ask the user for a number from within the main function.
The entered number should be passed to a function that determines if the value is even or odd.
The function should return a message indicating whether the number is even or odd.
The message returned by the function should be printed from within the main function.
"""

def EvenROdd (): #defines the Even or Odd function.
    numinput=int(input("Please enter a number.")) #asks the user for a number.
    if numinput%2==0: #the modulo operator calculates the remainder when the user's number is divided by 2. If there's no remainder, it passes.
        print(f"The number you input ({numinput}) is even.") #prints that the user's number is EVEN.

    else: #if the number has a remainder when divided by 2, prints this instead.
        print(f"The number you input ({numinput}) is odd.") #prints that the user's number is ODD.

EvenROdd() #calls the Even or Odd function