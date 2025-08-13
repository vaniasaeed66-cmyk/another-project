import random
filehandle = open ("myfile.txt", "w")
thisnum = random.randint (0,100)
while thisnum != 0:
    thisLine = "this line has random value:" + str(thisnum) + "\n"
    filehandle.write(thisLine) 
    thisnum = random.randint(0,20)
filehandle.close()



