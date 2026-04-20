#encapsulation:
#it is a process where we are providing security to the class is called encapsulation

#real life example:
#medicine is stored inside the plastic coated capsul.
#You cannot access the medicine directly
#You only consume it safely through the capsule

#-------------------------------------------------------------------------
#ACESS SPECIFIER:

#to give security we use acess specifier

    #there are 3 types
        #public
        #protected
        #private
#---------------------------------------------------------------------

#1.PUBLIC ACESS SPECIFIER:

#Accessible from anywhere
#inside the class
#outside the class
#in child classes

#Just write it normally.

class virat:
    jersey_no = 18    # public variable
    position = 3      # public variable
    ch = "batter"     # public variable

    @classmethod
    def display(cls):  # public class method
        print(cls.jersey_no, cls.position, cls.ch)


object = virat()   # creating object
object.display()    # accessing public method

#--------------------------------------------------------------------------

#PROTECTED ACESS SPECIFIER:

#Accessible inside the class and in derived (child) classes,

#how to define protected?
#Use one underscore _ before the name.

#syntax: one underscore _ before the name

class rohit:
    _jersey = 45      #protected variables.start with _ underscore
    _pos = "opener"
    _ch = "batter"
    @classmethod
    def _show(cls):   #protected class method,
        print(cls._jersey,cls._pos,cls._ch)
object=rohit()
object._show()

#----------------------------------------------------------------------------------------

#PRIVATE ACESS SPECIFIER

#private means can be used only inside the same class”.
#Use 2 underscore _ before the name.
#Private = “Only inside the class”
#You cannot access private variables or methods outside the class
#You cannot access them in child classes also
#Only methods inside the same class can use them

# class dhoni:
#     __j=7
#     __ch="batter"
#
#     @classmethod
#     def __display(cls):
#         print(cls.__j,cls.__ch)
#
# object=dhoni()
# object.display()

#the above code is not correct

# to acess the private method or private var we have 2 methods
# 1.getters and setters
# 2.using property decorator


#1.getters and setters

#Getter → A method used to get (access) a private variable.
#Setter → A method used to set (update/change) a private variable safely.

class Student:
    def __init__(self,marks):
        self.__marks=marks     #private variable

    def __getter(self):
        return(self.__marks)

    def __setter(self,new):
        self.__marks=new

object = Student(75)
print("initially: ",object._Student__getter())  #syntax: object._class name__method()

object._Student__setter(50)
print("after changing:",object._Student__getter())


#using class method

class Student:
    __a = 1000
    __b = 5000

    @classmethod
    def __display(cls):
        print(cls.__a, cls.__b)     # fixed syntax

    def __init__(self, marks):
        self.__marks = marks

    def __getter(self):
        return self.__marks

    def __setter(self, new):
        self.__marks = new


object = Student(75)
print("initially:", object._Student__getter())

object._Student__setter(50)
print("after changing:", object._Student__getter())

object._Student__display()         # correct call


#-----------------------------------------------------------------------------

#using property decorator:

class potato:
    def __init__(self,price,weight):
        self.__price=price
        self.__weight=weight

    @property  #property decorator
    def amt(self):
        return(self.__price * self.__weight)

    @amt.setter          # for modification we use decorator
    def amt2(self,new):
        self.__price=new


object = potato(40,4)
print(object.amt)

object.amt2=50
print(object.amt)