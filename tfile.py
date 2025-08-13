fileHandle = open ("open myfile.txt", "w") #opens file, w for write,add backslash to start a new line 
fileHandle.write("this is my first line\n")#backslash to start a new line
fileHandle.write("this is my second line\n")
fileHandle.write("this is my third line\n")
fileHandle.close()

fileHnadle = open ("myfile.txt", "r") #r for read
fileHandle = oneline = fileHandle.readline()
print (oneline, end="") 
fileHandle.close ()

fileHandle= open ("myfile") #INCOMPLETE

fileHandle = open ("myfile.txt","a")
fileHandle.write ("this is my append line\n") #append at last line, if u want to change u have to write the whole thing again
fileHandle.close()

import random
filehandle = open ("myfile.txt", "w")
thisnum = random.randint (0,100)
while thisnum != 0:
    thisLine = "this line has random value:" + str(thisnum) + "\n"
    fileHandle.write(thisLine) 
    thisnum = random.randint(0,20)
fileHandle.close()


