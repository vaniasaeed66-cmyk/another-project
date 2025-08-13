fileHandle = open ("open myfile.txt","a")
fileHandle.write ("this is my append line\n") #append at last line, if u want to change u have to write the whole thing again
fileHandle.close()


fileHnadle = open ("myfile.txt", "r") #r for read
fileHandle = hello = fileHandle.readline()
print (hello, end="") 
fileHandle.close ()
