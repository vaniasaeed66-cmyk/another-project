#1 LINEAR SEARCH
myList = [0 for i in range(7)]
myList[1] = 2 
myList[2] = 4
myList[3] = 6 
myList[4] = 8
myList[5] = 10
myList[6] = 12
print(myList)
searchitem =int(input("please enter item to be found:"))
found=False
index=0
for index in range (0,len(myList)) :
    if searchitem == myList[index]:
        found=True
        position = index
if found==True:
    print ("Data is found at", position)
else:
    print ("Data not found")

#2 BINARY SEARCH (half the list to find)
myList = [0 for i in range(7)]
myList[1] = 2
myList[2] = 4
myList[3] = 6
myList[4] = 8
myList[5] = 10
myList[6] = 11
print(myList)
searchitem=int(input("please enter item to be found:"))
found = False
upperb= 7
lowerb=0
for index in range (0, len(myList)):
    index = ( upperb+lowerb)//2
    if searchitem== myList[index]:
        found=True
    else :
       if  searchitem > myList[index]:
           lowerb=index + 1
       else: 
           if searchitem < myList[index]:
             upperb = index-1
if found == True:
  print ("yo Data is found at", index)
else:
  print ("yo Data not found")

#3 BUBBLE SORT
mylist = [0 for i in range(8)]
mylist[1] = 2
mylist[2] = 5
mylist[3] = 3
mylist[4] = 8
mylist[5] = 6
mylist[6] = 4
mylist[7] = 1
print(mylist)
Temp=0
print("Not Sorted array", mylist)
def bubblesort(mylist):
     for i in range (0,len(mylist)): 
        for j in range (0, len(mylist)-1):
         if mylist[j]>mylist[j+1]:
           Temp=mylist[j]
           mylist[j]=mylist[j+1]
           mylist[j+1]=Temp
bubblesort(mylist)
print ("sorted array:" , (mylist))

#4 INSERTION
mylist=[3,6,24,8,45,1,4,7]
ub=8
lb=0
Temp=0
for index in range (1, len(mylist)):
    key = mylist[index] #1 =6
    place = index-1
    if mylist[place] > key:
        while place >= lb and mylist[place] > key:
         Temp = mylist[place + 1]
         mylist[place + 1] = mylist[place]
         mylist[place] = Temp
         place = place - 1

mylist[place + 1] = key 
print (mylist)

#5 STACKS 


      

   






