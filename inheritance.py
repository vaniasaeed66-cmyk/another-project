# INHERITENCE is that all attributes and methods of the base class is copied to the subclass
# the arrow pointing to is base class and from a subclass
# abstract class: jisclass keh abhi object nhi bantey thats called base class
# abstract class: a base class that is never used to create objects directly

# REFER TO LIBRARY SUB CLASS DIAGRAM IN NOTEBOOK

import datetime

# base class
class libraryItem:
    #constructor
    def _init_(self,t,c,i):
        self.__title = t
        self.__creator = c
        self.__itemID = i
        self.__onLoan = False
        # duedate is a DATE
        self.__dueDate = datetime.date.today()
    
    def borrowing(self):
        self.__onLoan = True
        self.__dueDate = datetime.date.today() + datetime.timedelta(weeks=3)
        # time delta adding in the time of three weeks
        # should be 'weeks' instead of 'week'

    def returning(self):
        self.__onLoan = False

    # borrowing and returning is self cuz it is library decision when to let user borrow and when they have to return

    def printDetails(self):
        print("Title:",self.__title)
        print("Creator:",self.__creator)
        print("Item ID:",self.__itemID)
        print("On Loan:",self.__onLoan)
        print("Due Date:",self.__dueDate)

    def getTitle(self):
        return self.__title

    def getCreator(self):
        return self.__creator

    def getItemID(self):
        return self.__itemID

    def getDueDate(self):
        return self.__dueDate

    def getOnLoan(self):
        return self.__onLoan

        # get are all predefined values

# subclass
class book(libraryItem):
    # constructor
    def _init_(self,t,c,i):
        libraryItem._init_(self,t,c,i)
        self.__isRequested = False
    
    def getIsRequested(self):
        return self.__isRequested

    def setIsRequested(self,r):
        self.__isRequested = r

    # create CD class and create an object

# another subclass
class CD(libraryItem):
    # constructor #calls baseclass and initialize any values needed to iitialize
    def _init_(self,t,c,i):
        libraryItem._init_(self,t,c,i)
        self.__genre = ""

    def getGenre(self):
        return self.__genre

    def setGenre(self,g):
        self.__genre = g

myBook = book("harry potter","JK rowling",123)
myBook.borrowing()
myBook.printDetails()