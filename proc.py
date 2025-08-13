#functions : 2 types 
#fruittful function , void(proc)
#void function/procedure (doesnot return a value)
#fruitful function returns a value

def InputOddNumber():
    num = int(input("input an odd number:"))
    while num%2==0: 
        num = int(input("enter an odd number, this is an even number!!"))
    return num #for a fruitful function write return

myvar = InputOddNumber()
print ("this is outside of function") 
print ("returned value:", myvar)


#void function
#count is a parameter
def printstar(count):
    for i in range (count):
        print("*", end ="")

#using print star 
#create 2 more functions
#printspace () that takes parameter and prints that many spaces
#nixline () that takes 2 parameters number of stars and number of spaces 
#and calls print space and print star 

def printspace (count):
    for i in range (count):
        print ("", end="")

def nixline (star, space):
    printspace(space)
    printstar(star)

line = nixline (4,4) #calling the function
print (nixline)

#pass by ref alt
def UpdateValue(num1 , num2 , num3):
    num1 = num1 + 1
    num2 = num2 + 2
    num3 = num3 + 3
    return num1, num2, num3
var1 = int(input("Enter number 1: "))
var2 = int(input("Enter number 2: "))
var3 = int(input("Enter number 3: "))
var1, var2, var3 = UpdateValue(var1, var2, var3)
print (var1, var2, var3)

#create a function pyramid() that takes lines of pyramid as a parameter
#it calls function printspace, printstar, UpdateValues
#example: pyramid(4)
    # *
   # ***
   #***** 

def printStar(count):
    for i in range(count):
        print("*",end="")

def printSpace(count):
    for i in range(count):
        print(" ", end="")

def updateValues(star, space):
    star +=2
    space -=1
    return star, space  

def pyramid(lines):
    star = 1
    space = lines - 1
    for i in range(lines):
        printSpace(space)
        printStar(star)  
        print()
        star,space = updateValues(star,space)

pyramid(4)
        




   

