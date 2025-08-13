#write a program  that reads in a positve integer of upto 20 digits 
#you should output the smallest palondromic number that is higher than the input the input
while num <=0 or len(str(num)) > 28:
    num = int (input("enter another number"))
    num +=1
ispal = True 
lvar = len(var)
found = False
while found == False:
    for pos in range (lvar//2):
        if var pos != var [var - pos - 1]:
            ispal= False
#example 
#input 17
#input 27

var = input ("enter a value")
#racecar
#rac e car , read three from left three from right
#0 1 2 3 4 5 6

#maheen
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


