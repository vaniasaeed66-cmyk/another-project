from random import randoint
print (random.randoint(1,10))

from random import randint
import time 
import os
for i in range (300):
    print ("time left {0}) seconds")

import random
secret = random.randoint (1,10)
found = False
lowerbound = 1
upperbound = 100
tries = 0
while not found:
    mid = (lowerbound + upperbound)//2
    tries +=1
    if secret == mid:
        found = True
    elif mid<secret:
        lowerbound = mid + 1
    else:
         upperbound = mid - 1 
print("totaltries:", tries)       

 #create a random number between 1-100
 #check if that number is part of fibonacci
import random 
randonum = random.randint(1,100)
prev = 1 
next = 1
new = 0

while next<randonum:
    new = prev + next
    prev = next 
    next = new
    print ("next num = ", next)
if next == randonum:
    print ("its in the series")
else:
    print ("its not in the series")

# MAHEEN NOTES
#question2
#create a random number between 1-100
#check if that number is part of fibonacci series

import random
randnum = random.randint(1,100)
print("Random =", randnum)

prev = 1
next = 1

while next<randnum:
    new = prev + next
    prev = next
    next = new
    print("Next num =", next)

if next == randnum:
    print("Its in the series")
else:
    print("Not in series")


    



