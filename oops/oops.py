#oops:(object oriented programming)

#def: oops is a programming approach that basically use class and object

#def: OOPs is a way to write programs using classes and objects so that code becomes easy to understand, reuse, and maintain.

#Why OOP?
#It helps to:

#Organize code better
#Reuse code easily
#Avoid duplication
#Make code more secure and easier to understand

#class: class is a blue print of  objecj (real time entity)
#          or
#A class is like a blueprint used to create objects.

#object : object is exact copy of class
#  or
#An object is a real-world entity created from a class.


#how to create class?
#using class keyword

#syntax

# class Cname:  #Cname always 1st character must be  uppercae
#       properties
#     functionalities
#

# class Cname:
#     a=100   #properties of class
#     b=200
# ob1=Cname()    #object = Cname() (how to create object)
# ob2=Cname()
#
# print(Cname.a)   #calling using class : (Cname.property)
# print(Cname.b)
#
# print(ob1.a,ob1.b)  #calling using object : (objename.property,objname.property)
# print(ob2.a,ob2.b)

#create a class using school name and create 3 classes and 3 object print using class and print using object
class School:
    sname = "peter"    #properties
    sloc = "delhi"
    principle = "ramya"

student1 = School()    #creating object
student2 = School()
student3 = School()

print(School.sname,School.sloc,School.principle)    #calling using class name(class_name . property)
print(student1.sname,student1.sloc,student1.principle)  #classing using object(object_name . property)

student1.sname="Dav"                                    # if we do any changes in object only that particular object will change
School.sname = "Tirumala school"                               # if we do any changes in class . all objects related to that class changes

print(student1.sname,student1.sloc,student1.principle)   # here sname change to Dav. for only this line

print(student2.sname,student2.sloc,student2.principle)
print(student3.sname,student3.sloc,student3.principle)



#example-2

class car:

    brand = "Toyota"  #class properties
    model = "Innova"
    color = "White"
    price = 1500000

object1 = car()     #creating an object
object2 = car()
object3 = car()
object4 = car()

print(car.brand,car.model,car.color,car.price)   #calling using class

print(object1.brand,object1.model,object1.color,object1.price)   #calling using object

car.brand="mg"
object1.price=12000

print(object1.brand,object1.model,object1.color,object1.price)
print(object2.brand,object2.model,object2.color,object2.price)
print(object3.brand,object3.model,object3.color,object3.price)
print(object4.brand,object4.model,object4.color,object4.price)


# what is method:?

#A method is also a function, but it is written inside a class and is always related to an object.
#When we call a method, we must use the object name.

class A:
    x=100
    y=100
ob1=A()
ob2=A()

print(type(ob1.x))
print(type(ob2.y))
print(type(ob1))
print(type(bool))

#difference between function and method

#Type	   Where it is defined     	How to call it	    Example
#Function   	Outside class	      By name	        greet()
#Method	       Inside class      	Using object	   s1.show()

# example difference between function and method

#This is a normal function (outside class)
def greet():
    print("Hello! I am a normal function.")

# This is a class with a method inside
class Student:
    def show(self):
        print("Hello! I am a method inside a class.")

# calling the function directly
greet()

# creating an object of the class
s1 = Student()

# calling the method using the object
s1.show()

#example :
class hi:
    def hello(self):
        print("i love you pavan")
obj = hi()
obj.hello()






