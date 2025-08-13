#yourname : STRING (keep defining variables in comments)
#myname : STRING
#mynumber
#yournumber
mynumber=7
myname = "vania"
#end allows you to stop the line from changing
#format function in print allows you to display values without commas
print ("hello {0}. my number is {1}".format(myname, mynumber), end='')
#input by defult is a string value
yourname = input ("enter your name:")
print ("Hello", yourname, end='')

#we write int to convert the input to integer since input is by default string. lookout out for where the input req needs to be integer value
yournumber=int(input("enter your number"))
yournumber= yournumber+1
print ("your number is", yournumber)

#SELECTION
#IF..THEN..ELSE
#THEN is replaced by colon
num=int(input("enter number"))
if num < 0:
    print ("neg")
#ELSE is directly under IF
#ELSE IF together is basically part of nested loop, use elif in pyhton 