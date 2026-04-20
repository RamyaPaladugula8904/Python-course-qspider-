#Comprehension:

#1.it is process of making a collection from a collection.
# with less number of instruction is called comprehension.

#2.we can use the mutable datatype for Comprehension.

#Types of Comprehensions in Python:

    # 1.list Comprehensions
    # 2.set Comprehensions
    # 3.dict Comprehensions
#------------------------------------------------------------------------------------


# 1.list Comprehensions:

#it is a process of making a list from a collection

#syntax-1: var=[value for var in collection if condition]

#Q.create a list in a range of 1 to 20 if the values are even?

out = [i for i in range(1,21) if i%2==0]
print(out)

#2.print sqr of the in if it is divisable by 3 in a given range of 1 to 30

result = [x*x for x in range(31) if x%3==0]
print(result)

#3.print str present in the list

items = [10, "apple", 25.6, "banana", True, "python"]
result = [n for n in items if type(n)==str]
print(result)

#4.print factorial of the int present in a list.

#this is recursiion process.
def fact(n):
    if n==0 or n==1:
        return 1
    return n*fact(n-1)

lst = [5, "hello", 3, 8, "world"]
out = [fact(i) for i in lst if type(i)==int]
print(out)

#both are correct
#normal ga factorial program

def fact(n):
    fact=1
    for i in range(1,n+1):
        fact=fact*i
    return fact
lst = [5, "hello", 3, 8, "world"]
out = [fact(i) for i in lst if type(i)==int]
print(out)


#syntax-2: var = [TSB if condition else FSB for variable in collection]

#Q.create a list of numbers that are divisible by 3 in a given range of 1 to 50 if it is not divisible by 3 then add 10 with that number

out = [i if i%3==0 else i+10 for i in range(1,51)]
print(out)

#print sqr of the number if it is divisable by 3 otherwise print cube of number in a range of 1 to 25

out = [i**2 if i%3==0 else i**3 for i in range(1,26) ]
print(out)

#--------------------------------------------------------------------------------

#2.set comprehension:

#it is a process of making a set  from a collection

#syntax-1: var={value for var in collection if condition}
#syntax-2: var = {TSB if condition else FSB for variable in collection}

#it is similar to list comphrension

#1.Get squares of numbers from 1 to 5
squares = {x**2 for x in range(1, 6)}
print(squares)

#2.Even Numbers Set
evens = {x for x in range(1, 21) if x % 2 == 0}
print(evens)

#3. Extract Unique Characters
chars = {ch for ch in "hello world"}
print(chars)

#4. Set of Tuples
# (number, square) for 1–5
pairs = {(x, x**2) for x in range(1, 6)}
print(pairs)

#5. Filtering With Conditions
#Numbers divisible by 3 but not by 5
nums = {x for x in range(1, 50) if x % 3 == 0 and x % 5 != 0}
print(nums)

#------------------------------------------------------------------------------------

#zip():

#zip() is an in built function
# zip() combines two or more iterables (lists, tuples, strings, etc.)

#syntax:
# for var1,var2,var3....in zip(col1,col2,col3...........)
#                     statement blocks

#------------------------------------------------------------------------------

# 3.Dictionary Comprehension:

#syntax-1: {k:v for var in collection if condition}
#syntax-2: {k:v for var1,var2,var3... in zip(col1,col2,col3...) if condition}
#syntax-3: {k:v1 if condition else v2 for var1,var2... in zip(col1,col2...)}

#in syntax-3. k:v1 is TSB and v2 is FSB

#syntax-1 example:
#1.Create a dictionary of even numbers and their squares from a list.

out = {n:n**2 for n in range(1,10) if n%2==0}
print(out)

#syntax2-example:

names = ['Alice', 'Bob', 'Charlie']
scores = [75, 45, 88]
out = {i:j for i,j in zip(names,scores)}
print(out)

#example-2
names = ['A','B','C']
marks = [49,78,91]
result = {i:j for i,j in zip(names,marks) if j>50}
print(result)


#syntax-3 example:
#syntax-3: {k:v1 if condition else v2 for var1,var2... in zip(col1,col2...)}

name = ['A','B','C','D','E','F']
marks = [52,94,41,87,61,50]

result = {i:'pass' if j>50 else 'fail' for i,j in zip(names,marks)}
print(out)

