"""
Filename: num guess game.py
Author: <Laudat, Noah>
Created: <04/12/2026>
Instructor: Burgess
"""

import random
total=0
x=(random.randint(1,100))
print (x)
y=-1
while y!=x:
    y = int(input("enter a non negative whole number you geek."))
    total+=1
    if y < x:
        print("too low, try again!")

    elif y > x:
        print("too high, try again!")

    elif y == x:
        print("correct!")

print("your total amount of guesses was:")
print(total)



