#recursion :

#recursion means function calling itself

#Recursion is a programming technique where a function calls itself again and again  until a certain condition  is true.

#syntax by chatgpt:

# def function_name(parameters):
#     # Base case → condition to stop recursion
#     if condition_to_stop:
#         return some_value
#
#     # Recursive case → function calls itself
#     else:
#         return function_name(modified_parameters)

#syntax by sir

# def fun_name(argment):
#     if condition:  #if this condition is satisfied it return one value
#         return value
#     return fun_name(args)

#Why do we use recursion?
#We use recursion mainly because it makes certain problems
# simpler, cleaner, and more natural to solve.

#advantages:

#1.code reusability
#2.it will increase code efficiency

#disadvantages:

#1.comploxity will be increase

#example
#factorial number?

#using for loop

# n=int(input("enter a number: "))
# fact=1
# for i in range(1,n+1):
#     fact=fact*i
# print(fact)

#using recurssion

# def factorial(n):
#     if n==0 or n==1:
#         return 1
#     return n*factorial(n-1)  #5*fact(5-1)
#                              #5*4!=120
# print(factorial(5))


#wap to find sum of n natural numbers using for loop

# n=int(input("enter a number: "))
# sum=0
# for i in range(1,n+1):
#     sum=sum+i
# print(sum)

#using recursion

def n_natural(n):
    if n==1:
        return 1
    return n + n_natural(n-1)
n = int(input("Enter a number: "))
result = n_natural(n)
print(result)

