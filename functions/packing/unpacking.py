#UNPACKING:

#Unpacking in Python means extracting values from a collection (like a list, tuple, or dictionary)
# and assigning them to variables in a single statement.

#TYPES OF UNPACKING:

#1.tuple unpacking or single unpacking
#2.dictionary unpacking or double unpacking

#1.tuple unpacking or single unpacking:

#Tuple unpacking means extracting the elements of a tuple into separate variables in a single line.

#example-1:
def unpack(a,b,c):
    print(a)
    print(b)
    print(c)
unpack(*(12,13,14))  #with and without star also it give output

#example-3:
#You can use * to gather “the rest” of the values:

a, *b = [1, 2, 3, 4, 5]
print(a)  # 1
print(b)  # [2, 3, 4, 5]


#example-3:

person = ("Alice", 25, "Engineer")

name, age, job = person

print(name)  # Alice
print(age)   # 25
print(job)   # Engineer

#2.dictionary unpacking or double unpacking:

#Dictionary unpacking lets you extract or expand key–value pairs using the ** operator.

def unpack(name,age):
    print(name)
    print(age)
unpack(*{'name':"ramya",'age':"23"}.items())

#example-2:
def greet(name, age):
    print(f"Hello {name}, you are {age} years old.")

person = {"name": "Alice", "age": 25}

greet(**person)




