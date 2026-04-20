##decorator:

#decorator is a function which is used to add some additional features
# to the main task without changing it.

#why decorator?
#when user have same pre task and post task but different main task that time user go for decorator

#types of decorators:

# 1. in-built decorator : class method,static method,abstract method
# 2.user define decorator : it is a decorator which is going to create as a user requirement

#-----------------------------------------------------------------------------------------------------

#2. user define decorator:

#syntax:

# def decorator(fun):
#     def inner(*args,**kwargs):
#         pre task
#         fun(*args,*kwargs)
#         post task
#     return inner
# @deco_name  #fname = deco_name(fname)
# def fname(args):
#     statement block
# fname(value)


#pre task and post task not manditary every time.according to question we have to solve the program
#---------------------------------------------------------------

#example:
#facebook login simulation:

def Facebook(func):   # it is a decorator function(fun) with fun argument
    def inner(*args,**kwargs):   #here it will pack pre and post tasks
        print("go to facebook.com")
        print("login")
        func(*args,*kwargs)  #unpack func here.This calls the original function that was passed into the decorator.
        print("logout")
    return inner

@Facebook
def A():
    print("upolad photo")

@Facebook
def B():
    print("comment")

@Facebook
def c():
    print("update profile")

A()
print()

B()
print()

c()
print()  #we are writing this print for space in output.actually it  is no need
#--------------------------------------------------------------

#Decorator to Count Execution Time:

import time

def Execution(func):
    def inner(*args,**kwargs):
        start = time.time()   #from import function we import our time
        func(*args,*kwargs)
        end=time.time()   #store end time
        print("execution time is:",(end-start))
    return inner

@Execution
def even(n):
    if n%2==0:
        print(n,"is a even number")
    else:
        print(n,"is a odd number")
even(40)

print() #no need this print.for space in output i took this

#----------------------------------------------------------------------------------------------------------------------------------------

#practice problems

#1.decorator to add delay (5 or 10 seconds)before execution

import time

def Delay_2sec(fun):
    def inner(*args,**kwargs):
        time.sleep(2)   #sleep() it is a function
        fun(*args,*kwargs)
    return inner

@Delay_2sec
def greet():
    print("hi i am late for 5 sec")
greet()

#----------------------------------------------------------------------------------

#2.decorator to always return positive output

def positive(fun):
    def inner(*args,**kwargs):
        out = fun(*args,*kwargs)
        return abs(out)    #abs() give absalute value
    return inner

@positive
def multi(a,b):
    return a*b
print(multi(12,-15))

#3.decorator to conevrt output into uppercase

def to_upper(fun):
    def inner(*args,**kwargs):
        out = fun(*args, **kwargs)
        print(out.upper())
    return inner
@to_upper
def greet():
    return ("hello world")
greet()


#4.decorator to print function name:

def function_name(fun):
    def inner(*args,**kwargs):
        print("function name:", fun.__name__)  #.__name__ this is inbuilt function to call any function name
        return fun(*args,**kwargs)
    return inner

@function_name
def greet():
    print( "hello")
greet()



#5.decorator to validate even number

def check(fun):
    def inner(*args,**kwargs):
        n=0
        if n%2==0:
            return fun(*args,**kwargs)
        else:
            print("not even")
    return inner

@check
def even(n):
    return n*n
print(even(8))

#6.decorator to repeat a function

def repeat(fun):
    def inner(*args, **kwargs):
        for i in range(3):
            fun(*args, **kwargs)
    return inner
@repeat
def exm():
    print("have a nice day")
exm()





