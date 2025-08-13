#errors
#1
numstr = input("enter an integer value")
try:
    num = int(numstr)
    print(num)
except:
    print("there was an error")

#2
num1 = int(input("enter number 1: "))
num2 = int(input("enter number 2: "))
try:
    ans =((num1 + num2)/(num1-num2))
except ZeroDivisionError:
    print("cant divide by zero")
finally: #to run no matter what, useful when running larger programmes
    print ("this works")    

 