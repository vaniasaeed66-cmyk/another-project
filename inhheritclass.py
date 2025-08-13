import datetime

# base class
class libraryItem:
    #constructor
    def __init__(self,t, c,i):
        self.__title = t
        self.__creator = c
        self.__itemID = i 
        self.__onLoan = False
        # dueDate is DATE
        self.__dueDate = datetime.date.today()

    def borrowing(self):
        self.__onLoan = True
        self.__dueDate = datetime.date.today() + datetime.timedelta(weeks=3)

    def returning(self):
        self.__onLaon: False

    def printDetails(self):
        print("Title:", self.__title)
        print("Creator:", self.__creator)
        print("Items ID:", self.__itemID)
        print("On Loan:", self.__onLoan)
        print("Due Date:", self.__dueDate)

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

class book(libraryItem):
    # constructor
    def __init__(self, t, c, i):
        libraryItem.__init__(self, t, c, i)
        self.__isRequested = False

    def getIsRequested(self):
        return self.__isRequested

    def setIsRequested(self , r):
        self.__isRequested = r

    # polymorphism: the method that behaves differently for different classes in the library
    def printDetails(self):
        libraryItem.printDetails(self)
        print("Is Requested:", self.__isRequested)


myBook = book("Harry potter", "JK Rowling", 123)
myBook.borrowing()
# calls subclass method
myBook.printDetails()

# create CD class and create an object

class CD(libraryItem):
    #constructor
    def __init__(self, t, c, i, g):
        libraryItem.__init__(self, t, c, i, g)
        self.__genre = " "

    def getGenre(self):
        return self.__genre

#inherit class code. aakhri wali cd class nahi banai woh notes ke page 49 se dekh ke banalena.
