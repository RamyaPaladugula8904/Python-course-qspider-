#generator:

#it is a  process of creating or generating a collection by using "yield",
#where the function that used to creat is called generator

# while using "yield" keyword, we need to do typecasting.
#initially it will store the object address.
#so if we need to print the output as value,we need to do the type casting

def exam():
    print("good morning")
    yield 1
    print("good evening")
    yield 2
print(list(exam()))   #to print yield do typecasting

#1.generator to produce square of a number from 1 to 10

def square():
    for i in range(1,11):
        yield i**2
print(list(square()))

#2.generator to yield the character of a string one by one
def string(n):
    for i in n:
        yield i
print(list(string("hello world")))

#3 generator to yield the upper case character of a string one bye one
# def string():
#     n=input("enter a string: ")
#     for i in n:
#         if "A"<= i<="Z":
#             yield i
# print(list(string()))

#4.generator for first N fibonacci number

def fibonacci(n):
  a,b=0,1
  for i in range(n):
      yield a
      a,b = b,a+b
print(list(fibonacci(10)))


#5.Generator to yield even numbers between two limits
def even(start,end):
    for i in range(start,end+1):
        if i%2==0:
            yield i
print(list(even(10,20)))

#6.generator to yield palindrom string from a list:
def palindrom(li):
    for i in li:
        if type(i)==str and i==i[::-1]:
            yield i
print(list(palindrom(["madam", "apple", "level", "hello", "noon", "python"])))




