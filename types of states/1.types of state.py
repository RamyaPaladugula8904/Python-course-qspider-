#what is state?
#properties and functionality of different class and object

#types of states

#1.static member/generic/class member
#2.specific/object member


#1.static member/generic/class member

#properties of our class is called as class member
class QSP:
    loc = "banglore"    # it is called as class properties/static member/class member/generic member
    trainer = " ramya"

ob1=QSP()
ob2=QSP()

print(ob1.loc)
print(QSP.loc)


#2.specific/object member

#Object Member = something stored inside the object
#Object member is a variable that is created inside the object.
# using self inside the __init__() method.


#there is no properties of object
#the object have properties of main class(class properties)
#

class School:
    name = "ABC school"  #class member/statis member

student1=School()  # creating an object of school class
student2=School()

print(student1.name) #calling using  object
print(student2.name)

student1.name="holy school"  #here school name is changed for student1
print("after changing")
print(student1.name)  #only that paticular student1 school name will change
print(student2.name)  #student2 school name remain same "ABC school"

#modification with respect to object change that particular object only

#example-2

class School:
    name = "ABC school"  #class member/statis member/class property

student1=School()  # creating an object of school class
student2=School()

student1.std="'VIII"  #These are called object properties (or object members, also known as instance variables).
student1.m1 = 67
student1.m2 = 90
student1.m3 = 45
student1.m4 = 88
student1.avg = (student1.m1 + student1.m2 + student1.m3 + student1.m4) / 4

print(student1.m2)
print(student1.avg)


#What is __init__()?

#__init__() is a special method in Python classes.
#It runs automatically whenever you create a new object from a class.
#It’s also called a constructor, because it helps to “construct” or set up the object.
#self store address of a particular object

#example-3:

class Bank:
    Bname="SBI"   #class property

    def __init__(self,name,phone,address):   #constructer method
        self.name = name
        self.phone = phone
        self.address = address

c1=Bank("ramya",123456789,'chennai')
c2=Bank("pavan",123456,"andhra")       #These two lines create two objects

print(c1.name)
print(c2.name)
print(c1.name,c1.phone,c1.address)





