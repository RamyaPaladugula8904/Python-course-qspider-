#assertion:

#An assertion is a statement that checks whether a condition is true.
#If the condition is true, the program continues.
#If the condition is false, the program stops and shows an AssertionError.

#keyword: assert

s1=input("enter: ")
s2=input("enter: ")

assert len(s1)==len(s2),'it should be equal'

print(s1+s2)

#example-2

x = 10
assert x > 5   # True → no error
print("Program continues")

#Example when assertion fails

x = 2
assert x > 5   # False → AssertionError
print("This will not run")

