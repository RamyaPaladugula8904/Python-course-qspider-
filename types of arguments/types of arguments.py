#there are 4 types of arguments

# 1.POSITIONAL ARGUMENTS
# 2.DEFAULT ARGUMENTS
# 3.KEYWORD ARGUMENTS
# 4.VARIABLE ARGUMENTS

# 1.POSITIONAL ARGUMENTS:

#whatever arguments we pass  while defining the function.that arguments we called as positional arguments

#example:

def add(x,y):
    print(x+y)
add(2,3)      # positional arguments

#2.default arguments:

#A default argument is a parameter that has a predefined value in the function definition.
#If the user doesn’t provide a value for that parameter when calling the function, the default value is used automatically.

#example-1:
def add(a,b=0):
    print(a+b)
add(12,34)   #o/p is 12+34=46

#example-2:

def add(a,b=6): # here 6 is default value
    print(a+b)
add(12)   # user forgot to give b value.now it take 6 in place of b
          # o/p is 12+6=18

#3.KEYWORD ARGUMENT

#when user pass value in the form of key and value pair is called as keyword argument

#A keyword argument is an argument you pass to a function by using the parameter’s name.
#It tells Python which value belongs to which parameter, so the order doesn’t matter.


def add(a, b):
    print(a + b)

add(b=20, a=10)


#There are five main types of arguments used in functions:

#No.	Type	                                    Simple Definition	                                     Example

#1️⃣	Positional Arguments	                      Values passed in order	                                 add(2, 3)
#2️⃣	Keyword Arguments	                           Values passed by name	                                 add(a=2, b=3)
#3️⃣	Default Arguments	                           Have a predefined value	                                def add(a, b=5):
#4️⃣	Variable-length Positional Arguments (*args)	Accepts many values as a tuple	                        def add(*nums):
#5️⃣	Variable-length Keyword Arguments (**kwargs)	Accepts many key=value pairs as a dictionary             def show(**info):