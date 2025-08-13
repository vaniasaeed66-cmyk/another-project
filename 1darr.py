#in python there no arrays but the equivilant data structure is called a list.
list1 = () #list initialize
#appends at the end of a list
#index 0 (starts from 0)
list1.append ("babr azam")
#index 1
list1.append ("virat kohli")
#index 2
list1.append ("viv richards")

for i in range (3):
    print(list1[i]) #prints list

#arrName = [initial value for i in range(size of Arr)]
mylist = (0 for i in range (10))
mylist[2]=5 #store 5 in index 2
mylist[4]=3
print (mylist[4])
print (mylist)

#ask user for the number of students in a class and create an, array: marks, for all the students
#take input for the marks(out of 25)
#create another array that stores the percentage of the marks for each student
StdCount = int (input("enter number of students"))
marks = [0 for i in range (StdCount)] 
per = [0.0 for i in range (StdCount)]
#marks input
for i in range (StdCount):
    print ("enter marks for student",i+1)
    marks[i] = int(input())

#percentage calc
for i in range (StdCount):
    per[i] = marks[i]*4 #why did we *4, what i represent

for i in range (StdCount):
    print("percentage for student {0} is {1}".format (i+1,per[i]))    

