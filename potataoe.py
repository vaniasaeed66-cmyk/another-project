

total = int (input("input total inputs req : "))
even = 0
odd=0
count= 0
for i in range (total):
    num = int (input("enter your num:"))
    count = count + num
    if num % 2 == 0:
       even = even +1
    if num%2 != 0:
       odd = odd +1
avg = count//total
print ("avg is", avg, "even no",even, "odd nums", odd)
