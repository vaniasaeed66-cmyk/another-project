print ("enter num 1:")
num = int(input())
largest = num
smallest= num
for i in range (2,11):
     print ("enter num :",i)
     num = int(input())  
     if num > largest:
      largest = num
     if num < smallest:
      smallest = num
print ("l num is", largest)
print ("s num is", smallest)



num = int(input("enter your number"))
for i in range  (0,10):
   ans = num * i
   print ("{0} * {1} ={2}".format(num,i,ans)) #print induntation resulted in table, otherwise only giving te last value



