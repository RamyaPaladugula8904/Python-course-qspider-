#Global Variable

#1.A global variable is the one that is declared outside a function.
#2.It can be used anywhere in the program — both inside and outside functions.
# Example:

x = 10   # global variable

def show():
    print(x)   # can access global variable inside the function

show()
print(x)   # can also access it outside

#What is global keyword?
#The global keyword is used inside a function to tell Python that
#we want to use the global variable (the one declared outside the function)

# Why we need it

#Normally, if you assign a value to a variable inside a function,
#Python automatically treats it as a local variable.

#If you want to change a global variable’s value inside a function,you must use the global keyword.

x = 10

def change():
    global x       # tell Python to use the global variable x
    x = x + 5
    print("Inside function:", x)

change()
print("Outside function:", x)

#Rules to Remember

#Use global keyword only inside a function.
#It allows you to read and modify a global variable.
#If you don’t use it, Python will create a new local variable with the same name.

#example2
a = 5
b = 10

def test():
    global a
    a = a + 10    # modify global 'a'
    b = 20        # this is local variable (new one)
    print("Inside function: a =", a, ", b =", b)

test()
print("Outside function: a =", a, ", b =", b)

#local variable

#1.A local variable is the one that is declared inside a function.

#2.It can be used only inside that function, not outside.

def show():
    y = 20    # local variable
    print(y)

show()
#print(y)    # ❌ Error: y is not defined