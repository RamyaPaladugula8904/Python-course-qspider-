#abstraction:

#Abstraction in programming means:
# Showing only the important details and hiding the unnecessary ones.

#Definition:
#Abstraction is the process of hiding internal implementation details and showing only what is necessary to the user.

#abstract class
# class contain at least one abstraction method that class is called abstract class

#abstract method:
#An abstract method is a method that is declared but has no body (no implementation).
 #(or)
 #Abstract Method = A method with no body.
#It tells child classes: “You must implement this method.”

#concrete class: if a class doesnot contain abstract method is called concrete class

from abc import ABC, abstractmethod

class Animal(ABC):        #ABC is abstract class
    @abstractmethod       #decorator tharavatha rasina method ne abstract method aantaru
    def sound(self):     #abstraction method
        pass             ## No implementation here

class Dog(Animal):       #concrete class
    def sound(self):
        return "Bark"

class Cat(Animal):
    def sound(self):
        return "Meow"

d = Dog()
d1=Cat()
print(d.sound())   # Bark
print(d1.sound())

#Create an abstract class MathOperation with an abstract method calculate(a, b), then create four subclasses: Addition, which returns a + b; Subtraction, which returns a – b; Multiplication, which returns a × b; and Division, which returns a ÷ b

from abc import ABC,abstractmethod

class mathoperation(ABC):
    @abstractmethod
    def calculate(self,a,b):
        pass
class addition(mathoperation):
    def calculate(self,a,b):
        return(a+b)
class subtraction(mathoperation):
    def calculate(self, a, b):
        return(a-b)
class multiplication(mathoperation):
    def calculate(self, a, b):
        return(a*b)
class division(mathoperation):
    def calculate(self, a, b):
        return(a/b)

add=addition()
sub=subtraction()
mul=multiplication()
div=division()

print(add.calculate(10, 5))
print(sub.calculate(10, 5))
print(mul.calculate(10, 5))
print(div.calculate(10, 5))


#Create an abstract class InterestCalculator with an abstract method calculate(p, r, t), then define two subclasses: SimpleInterest, which returns the simple interest using the formula (p * r * t) / 100, and CompoundInterest, which returns the compound interest using the formula *p * (1 + r/100)*t - p

from abc import ABC,abstractmethod
class intrestcalculate(ABC):
    @abstractmethod
    def calculate(self,p,r,t):
        pass
class simpleintrest(intrestcalculate):
    def calculate(self,p,r,t):
        return((p * r * t) / 100)
class compoundintrest(intrestcalculate):
    def calculate(self, p, r, t):
        amount = p * (1 + r / 100) ** t
        return(amount - p)

si = simpleintrest()
ci = compoundintrest()

print(si.calculate(10000, 5, 2))
print(ci.calculate(10000, 5, 2))





