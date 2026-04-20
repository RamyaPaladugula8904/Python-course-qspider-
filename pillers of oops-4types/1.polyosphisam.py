#1.Polymorphism:(many forms)

#Polymorphism = “Poly” (many) + “Morphism” (forms)

#Same function name behaving differently depending on the object.
#A function name can be the same, but the output changes depending on the object.

#1.method overloading
#2.operator overloading


#1. Method Overloading:

#Method Overloading means same method name, that execute different different work
#method ovrloadinf and function overloading both are same
#this process is called function overriding or method overriding
#Python does not support method overloading like Java or C++,
#but we can simulate it using:
#default parameters
#method over loading means Using the same method name with different parameters (different number or type of arguments) to perform different tasks.

def sam():
    print("poly")   #Python stores this function first.
def sam(a,b):
    print(a+b)     #Now Python replaces the old sam() with this new one.
def sam(a,b):
    print(a*b)     #Again, Python replaces the previous sam(a,b).
sam(12,15)         #Since only the last function exists:

#This means:

#If you write multiple functions with the same name,
#The latest one will overwrite the previous ones.
#initially method overloading is not possible  in python

# what is called monkey paching?
#it is a process of passing address of function to a variable.that variable act as a function

#Monkey patching means:
#👉 changing behavior of something (class, function, or module) at runtime by reassigning it.
#

# def sam():
#     print("poly")
# A=sam
# def sam(a,b):
#     print(a+b)
# B=sam
# def sam(a,b):
#     print(a*b)
# c=sam
# A()
# B(12,15)
# c(12,15)

#example-2:


def A(a,b):
    print(a*b)
var1=A         #var1 refers to multiply function.

def A(a,b):
    print(a/b)
var2=A         #var2 refers to divide function.

def A(a,b):
    print(a+b)
var3=A         #var3 refers to addition.

def A(a,b):
    print(a-b)
var4=A           #var4 refers to subtraction.

var1(12,2)
var2(12,2)
var3(12,2)
var4(12,2)
#--------------------------------------------------------------------------------------------------------------
#all the operators that we use in python are in_built
#2.operator overloading:

#Operator overloading is done using special methods (also called magic methods)
#Operators behave differently for objects

#simple definition:
#Operator overloading allows us to redefine how operators work with user-defined objects by using special magic methods.
#Same operator, different behavior depending on the object.

#Example:
#+ normally adds numbers, but with operator overloading it can also add two objects (like two students’ marks).


class good:
    def __init__(self,p):       #constructor method
        self.p=p
        # Operator overloading
    def __add__(self,other):            #magic method
         return (self.p + other.p)

ob1=good(100)
ob2=good(200)
print(ob1+ob2)

#example-2

class point:

    def __init__(self,A):       #constructor method
        self.A=A
    def __sub__(self,other):    #magic method
        return(self.A - other.A)

ob1=point(2000)
ob2=point(500)

print(ob1-ob2)

#example-3

class multiplication:
    def __init__(self,X):
        self.X=X
    def __mul__(self,other):            #magic method
        return(self.X * other.X)
ob1=multiplication(2)
ob2=multiplication(3)

print(ob1*ob2)

#example-4

class addition:
    def __init__(self,q):
        self.q=q
    def __add__(self, other):
        return(self.q + other.q)
ob1=addition([1,2,3])
ob2=addition(["good"])

print(ob1+ob2)

#example on multivalue data type

class bus:
    def __init__(self,A):
        self.A=A
    def __len__(self):
        return len(self.A)
    def __getitem__(self,index):
        return self.A[index]
object = bus('tiger')
print(len(object))
print(object[0])
