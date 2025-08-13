# write a program that reads in a positive integer of up to 20 digits
#  you should output the smallest palindromic number that is higher than the input

# example
# input: 17
# 1 and 7
#1 8, 1 9, 2 0, 2 1, 2 2
# output: 22

num = int(input("enter your number"))
while 0>num and len(str(num)) <= 20:  #why num<0 and not >0
    num = int(input("enter your number"))
var=str(num)
num=+1

ispal = True
var1 = len(var)
found = False # found is for next palindrome
while found == False:
    for pos in range (var1//2):
        if var[pos]!= var [var1 - pos - 1]: #this line???
            ispal = False
    if  ispal ==False:
        var = str((int(var)+1))
        var1 = len(var)
        ispal = True
    else:
        found = True
print ("this is the next palindromic number:",var)
