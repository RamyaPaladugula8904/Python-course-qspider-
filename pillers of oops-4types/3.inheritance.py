#inheritance

#inheritance is the process of creating new class from already existing class.
#existing class is also called as super class,base class,parent class.
#newly created class is called as subclass,derived class or child class.

#syntax:

#class <base class>:
   #---
   #---
#class <derived class>(<base class>):
  # -----
  # -----

#--------------------------------------------------------------------------------------------------------------------

#what is base class(or)super class?
#it is a class which is ready to give resources to another class

#what is derived class (or)sub class?
#it is a class which is ready to take resources from from another class.

#advantages :-

# 1.code reusability
# 2. code extensability
# 3. time saving


#there are 5 types of inheritance:

# 1.single level inheritance
# 2.multi level  inheritance
# 3.multiple  inheritance
# 4.hierarchical inheritance
# 5.hybrid inheritance

#------------------------------------------------------------------------------
# 1.single level inheritance:

#it is a process of creating a new class from only one base class

#means okka base class and okka derived class a untadi.
#single child for single parent we called as single level inheritance


#example-1
class A:  # A is parent class
    a=100 #class property
    b=300

    @classmethod
    def display(cls):
        print(cls.a,cls.b)

class B(A):      #syntax: class child(parent)
                 #B(A) means B inherits from A.
    c=900        #c is the property of B
    @classmethod
    def show(cls):
        print(cls.c)
ob=B() #created object
ob.show()
ob.display()

#example-2

class Animal:         #parent class
    def sound(self):  #object method
        print("sound of animal")

class Human(Animal):   #syntax class child(parent)
    def voice(self):
        print("speaking")

soham=Human()  #create object
soham.sound()  #obj.method()
soham.voice()

#example-3
#Method Overriding example

class school:
    def student(self):
        print("my name is ramya")
class place(school):
    def student(self): #overriding parent method
        print("i am studing engineering")

object = place()

object.student()

#example-4


#------------------------------------------------------------------------------------

#next concept

#CONSTUCTOR CHANGING:
#------------------------
#constructor will help ue to pass the value while we are creating the object

class A:  # parent class
    def __init__(self, p):  #  parent constructor of A
        self.p = p

class B(A):   # child class
    def __init__(self, m, p):   # constructor method of B
        super().__init__(p)     # call parent constructor A class
        self.m = m

    def display(self):
        print(self.m, self.p)

ob = B(100, 200)
ob.display()

#-----------------------------------------------------------------------------------------------

## 2.multilevel  inheritance

#it is process of deriving a new class from already derived class

#A chain of inheritance: Parent → Child → Grandchild
#Class A  →  Class B  →  Class C
#Class C inherits from B, and B inherits from A.
#So Class C indirectly gets everything from Class A also.

#example:
# Level 1: Base class
class Vehicle:
    def start(self):
        print("Vehicle: Starting engine...")

# Level 2: Inheriting Vehicle
class Car(Vehicle):
    def drive(self):
        print("Car: Driving on the road...")

# Level 3: Inheriting Car
class ElectricCar(Car):
    def charge(self):
        print("ElectricCar: Charging the battery...")

# Creating object of ElectricCar
obj = ElectricCar()

obj.start()   # From Vehicle
obj.drive()   # From Car
obj.charge()  # From ElectricCar


#example-1
class A:  #A is parent class
    a=100
    b=200
    @classmethod
    def display(cls):
        print(cls.a,cls.b)
class B(A):   #b inheritance property of A
    c=400
    @classmethod
    def show(cls):
        print(cls.c)
class c(B):
    d=600
    @classmethod
    def view(cls):
        print(cls.d)

object=c()
object.display()
object.show()
object.view()

#-------------------------------------------------------------------

## 3.multiple  inheritance:

#it is a process of creating a new class or deriving a new class  from more than one base class.

#One child class inherits from two or more parent classes.
#def:When a class inherits from more than one parent class, it is called multiple inheritance.
#in multiple inheritence there is multiple parent class.but only single child class
#here we had many parent classes but hey are linked to one child class

class Animal:  #parent class
    name="dog"
    work="bark"
    @classmethod
    def A(cls):
        print(cls.name,cls.work)

class Animal2:  #another parent class
    n="cat"
    colour="white"
    @classmethod
    def details(cls):
        print(cls.n,cls.colour)

class tiger(Animal,Animal2):  #child class -->  class child(parent)
    na="royal"
    @classmethod
    def see(cls):
        print(cls.na)

object=tiger()
object.A()
object.details()
object.see()

#--------------------------------------------------------------------------------

# 4.hierarchical inheritance:

#it is process of creating more than one derived classes from only one base class

#One parent class → many child classes.
#it is quite opposite to multiple inheritance
#in hierarchical inheritance there is one single parent and multiple child class

class A:  #parent class
    a=1000  #class property
    b=2000
    @classmethod
    def display(cls):
        print (cls.a,cls.b)

class B(A):   #child class -->syntax: class child(parent)
    c=3000
    @classmethod
    def show(cls):
        print(cls.c)

ob=B()  #create object
ob.display()
ob.show()

class c(A):   #child class-2
    d=5000
    @classmethod
    def view(cls):
        print(cls.d)

oc=c()
oc.display()
oc.view()

#example-2

class parent:
    def display(self):
        print("i am a parent class")

class child1(parent):
    def show(self):
        print("i am a child class-1")

object=child1()

object.display()
object.show()

class child2(parent):
    def view(self):
        print(" i am child class-2")

object=child2()

object.display()
object.view()

#-------------------------------------------------------------------

print("next hybrid")

#hybrid inheritance:

#A mix of two or more types (e.g., multiple + multilevel + hierarchical).
#it i the combination of multiple types inheritance is called as hybrid inheritance
#it follows multiple types of inheritance inside single inhertance

class A:  #parent class
    a=100
    b=200
    @classmethod
    def display(cls):
        print(cls.a,cls.b)

class B(A):  #child1
    c=300
    @classmethod
    def show(cls):
        print(cls.c)

class c(A):  #child2
    d=400
    @classmethod
    def view(cls):
        print(cls.d)

class D(B,c):   # Hybrid: inherits from BOTH B and C
    e=500
    @classmethod
    def info(cls):
        print(cls.e)

obj = D()

obj.display()
obj.show()
obj.view()
obj.info()


#example-2

class Animal:   # Parent class
    kingdom = "Animal Kingdom"

    @classmethod
    def show_kingdom(cls):
        print(cls.kingdom)


class Mammal(Animal):   # Child 1 of Animal
    warm_blooded = True

    @classmethod
    def show_mammal(cls):
        print("Mammal:", cls.warm_blooded)


class Bird(Animal):   # Child 2 of Animal
    can_fly = True

    @classmethod
    def show_bird(cls):
        print("Bird:", cls.can_fly)


class Bat(Mammal, Bird):   # Hybrid class (inherits Mammal + Bird)
    night_animal = True

    @classmethod
    def show_bat(cls):
        print("Bat:", cls.night_animal)


# Creating object of Bat
obj = Bat()

obj.show_kingdom()   # From Animal
obj.show_mammal()    # From Mammal
obj.show_bird()      # From Bird
obj.show_bat()       # From Bat




#example-3

class parent:
    def display(self):
        print("i am parent")

class child1(parent):
    def show(self):
        print("i am child1")

class child2(parent):
    def view(self):
        print("i am child2")

class multiple(child1,child2):
    def info(self):
        print("i am multiple inheritance")

object=multiple()

object.display()
object.show()
object.view()
object.info()




