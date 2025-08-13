import random
print(random.randint(1,10)) #library.function(first,last) inclusive of theses values
#since we are only using this one function in python we can use
from random import randint
#then we dont need to use library name every time
print(randint(1,10))

#create a andom number between 1-100, program should guess the secret number within 10 tries
search = randint(1,100)
print(search)
count = 0
first = 1
last = 100
found = False
while count < 11 and not found:
    count += 1
    mid = (first + last) // 2
    print("Guess {0} = {1}".format(count,mid))
    if mid == search:
        print("correct guess")
        found = True
    elif mid < search:
        first = mid + 1
        print("guess too small")
    else:
        last = mid - 1
        print("guess too large")
print("Total tries: ", count)

#create a randome number between 1 - 100, check if that number is part of the fibonacci series
num = randint(1,100)
print(num)
P1st = 1
P2nd = 1
found = False
output = P1st + P2nd
while not found and output <= num:
    if num == 1:
        found = True
    elif num == output:
        found = True
    else:
        P1st = P2nd
        P2nd = output
    output = P1st + P2nd
if found == False:
    print("number not in fibonacci series")
else:
    print("Yes number is present in fibonacci series")


#create a randome number between 1 - 100, check if that number is part of the fibonacci series
randnum = randint(1,100)
prev = 1 
next = 1
while next<randnum:
    new = prev + next
    prev = next 
    next = new
    print("New num :", next)

if next == randnum:
    print("It is in the series")
else:
    print("not in the series")

