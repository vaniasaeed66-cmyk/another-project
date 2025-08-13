# A palindromic number is one that is the same when its digits are reversed
# For example:
# 98789 is a palindrome;
# 12344321 is a palindrome;
# 12345 is not a palindrome as it becomes 54321 when reversed.
# Except for 0, a palindromoc number's left-most digit must be non-zero.

# write a program that reads in a positive integer of up to 20 digits
#  you should output the smallest palindromic number that is higher than the input

# example
# input: 17
# 1 and 7
#1 8, 1 9, 2 0, 2 1, 2 2
# output: 22

# input: 343
# output: 353

num = int(input("Enter a number"))
# input validation
while num<=0 and len(str(num))<=20:  #why num<0 and not >0
    num = int(input("Enter a number"))
num +=1
var = str(num)
# racecar
# 0 1 2 3 4 5 6 
# r a c e c a r
# length is 7
# 3 7 3 (check the 3 characters both from right and left side)
# 0 = len-0-1
# 1 = len-1-1
# 2 = len-2-1
# position = len-position-1

isPal = True
lvar = len(var)
found = False
while found == False:
    for pos in range(lvar//2):
        if var[pos] != var[lvar-pos-1]:
            isPal = False
    if isPal == False:
        var = str((int(var)+1)) #this line ???
        lvar = len(var)
        isPal = True
    else:
        found = True
# found to check next palindrome
# ispal to check if our number is plaindrome or not
print("This is the next palindromic number:", var)

