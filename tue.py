#object oriented programming
#class:a type that combines a data structure with the method that operates on the data structures
#object:a variable instance of a class
#encapsulation :combining data and subroutines in a class and restricting external acceessto the data
#constructor:a special type of method that is called to create a new object and initialize its attributes
#setter:a method to set the values of asssociates attributes(assign)
#getter:a method to fetch to access/get values of its associate attributes (fetch)
# def class
class car:
    # _ _init_ _()= constuctor
    # _ _ = private   _ _ = double underscore (double underscore means its private)
    # self = object is referrring to itself 
    def __init__(self, v):
        self.__vehicleID = v
        self.__registration =""
        self.__dateOfRegistration = None 
        self.__engineSize= 0
        self.__purchasePrice = 0.0

    def setRegistration(self,r): #set is for values that can change
        self.__registration = r #r is the value weare asking it to give

    def setDataOfRegistration(self,d):
        self.__dateOfRegistration = d

    def setPurchasePrice(self, p):
        self.__purchasePrice = p

    def getVehicleID(self): #get is for values that will not change
        return self.__vehicleID

    def getRegistration(self):
        return self.__registration

    def getDateOfRegistration(self):
        return self.__dateOfRegistration

    def getEngineSize(self):
        return self.__engineSize

    def getPurchasePrice(self): #why is purchase price get
        return self.__purchasePrice

    def printDetails(self):
        print("ID:", self.__vehicleID) 
        print("Engine Size:", self.__engineSize)
        print("Registration:", self.__registration)
        print("Purchase Price:", self.__purchasePrice)
        print("Registration Date:", self.__dateOfRegistration)

# create object
myCar = car("ABC123",1200)
myCar.setRegistration("XYZ456")
myCar.setPurchasePrice(999999)
myCar.setDataOfRegistration("21/2/23")
myCar.printDetails()


# create an array of 18 cars and ask user for input
# print details for all the cars