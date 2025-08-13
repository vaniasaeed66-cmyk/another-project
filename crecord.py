#to save rec we need binary files not text files
import pickle
#record
class car:
    #no  __  as the attributes are public
    def __init__(self): 
       self.VehicleID=""
       self.registration =""
       self.DateOfRegustration = ""
       self.EngineSize=0
       self.PurchasePrice = 0.00    


myCars = [car() for i in range (100)]
#used to initalse the values in myCars array
for i in range (100):
    myCars[i].vehicleID= i+1

fileHandle = open("carFile.DAT", "wb") #wb for write
for i in range (100):
    pickle.dump(myCars[i],fileHandle)
fileHandle.close()
