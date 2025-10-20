# -*- coding: utf-8 -*-
"""
Created on Mon Oct  6 16:40:47 2025

@author: Raph

Use your newly acquired knowledge of the for loop to complete the following tasks. Print all values to the console in each case.

Write a loop that counts up from 0 to 50 in increments of 1.
Write a loop that counts down from 50 to 0 in decrements of 1.
Write a loop that counts up from 30 to 50 in increments of 1.
Write a loop that counts down from 50 to 10 in decrements of 2.
Write a loop that counts up from 100 to 200 in increments of 5. You may include all loops in a single project
"""

# How do I even begin to explain these? I think I'll just say what the loop does without anything else.
for x in range(50): # A loop that counts up from 0 to 50 in increments of 1.
    print(x)

print() # Prints a space just to separate the output of the loops from eachother.

for x in range(50,-1,-1): # A loop that counts down from 50 to 0 in decrements of 1.
    print(x)

print()

for x in range(30,51): # A loop that counts up from 30 to 50 in increments of 1.
    print(x)
    
print()

for x in range(50,8,-2): # A loop that counts down from 50 to 10 in decrements of 2.
    print(x)
    
print()

for x in range(100,205,5): # A loop that counts up from 100 to 200 in increments of 5.
    print(x)