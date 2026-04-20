#Definition:

#Packing means putting multiple values together into a single variable —
# usually inside  a tuple, list, or dictionary.

#1.tuple packing or single packing

def pack(*var):
    return var
print(pack(12,13,14,15,16,17))


#Example 1: Function Packing using args
#If you don’t know how many arguments will come, you can pack them using *args
#if we are passing single star means contoller will pack data in the form of single packing
def show(*numbers):
    print(numbers)

show(10, 20, 30, 40)
#All arguments are packed into one tuple named numbers.

#2.dictionary packing or double packing:
#if we are passing 2 stars means controller will pack data in the form of  dictionary

def packing(**var):
    return var
print(packing(name="Ramya", age=22, city="Hyderabad"))


#In short:

#Type	           Symbol    	Example   	Result Type
#Argument Packing	*	      def f(*x): 	Tuple
#Keyword Packing	**	     def f(**x): 	Dictionary