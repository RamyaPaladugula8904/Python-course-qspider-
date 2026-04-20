#types of methods

#there are 3 types of methods

#1.object method
#2.class method
#3.statis method


#1.object method:?

#object method is a method that only work on object

#Term	               Meaning
#Object method	       A method  inside a class that works on object’s property
#Always has	           self as first argument
#Accessed using  	   Object name + dot + method name
#Example	           A.display() or s1.deposit()

class bank:      #define class

    Bname='ICIC'   #class properties
    loc="delhi"

    def __init__(self,Customer_name,Caccno):   #constructor method
        self.Customer_name = Customer_name     #object properties
        self.Caccno = Caccno

    def display(self):          #object method
        print(self.Customer_name)
        print(self.Caccno)

A=bank('ramya',123456789)  #creating an object

A.display()  #calling a method

#--------------------------------------------------------------------------------------------------
print()
print("class method outputs next ")

#2.class method:?

#class method a type of method that only work on class property

class hospital:
    Hname = "kims"
    loc = "banglore"

    def __init__(self,pname,pid):  #constructor method
        self.pname=pname
        self.pid=pid

    def display(self):      #object method,self refers to object
        print(self.pname)
        print(self.pid)

    @classmethod      #decorator to define a @classmethod
    def show(cls):    # cls refers to the class
        print(cls.Hname)
        print(cls.loc)

A = hospital("ramya",'p001')   #calling object
B = hospital("pavan",'p002')

A.display()    #calling a  object method
B.display()

hospital.show() #calling class method

#--------------------------------------------------------------------------------------------------------------------
print()
print("next static method outputs")

#3.static method?

#static method is a method that helps us to class method and object method
#it does not depend on class method and object method

class bank:
    Bname = "icic"
    loc = "delhi"

    def __init__(self,Cname,phone,balance=1000): #constructor method
        self.Cname = Cname  #object properties
        self.phone = phone
        self.balance = balance

    def display(self):   #object method
        print(self.Cname)
        print(self.phone)
        print(self.balance)

    def change_phone(self,new):    #update phone number
        self.phone=new

    def change_balance(self,amt):   #update balance
        self.balance =  amt

    @staticmethod
    def add(x,y):
         print(x+y)


A=bank("ramya",9876543211,150000)
A.display()

# A.change_phone(1234567)
# A.display()

A.change_balance(1200)
A.display()

A.add(1000,1200)



#️Difference Between All Three Methods?

#Feature	        Object Method	                      Class Method	              Static Method

#Belongs to	          Object	                             Class	                    Class (but no data)
#First parameter	  self	                                 cls	                    None
#Works with	          Object data	                         Class data	                No data
#Defined using	      Normal def()	                         @classmethod	            @staticmethod
#Called using	     object.method()	                     ClassName.method()	        ClassName.method()
#Example	         A.display()	                         Bank.change_location()	    Bank.bank_rules()