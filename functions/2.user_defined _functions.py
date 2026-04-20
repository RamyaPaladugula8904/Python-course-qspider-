#what is user defined function:
#A user-defined function is a function that you create yourself to perform a specific task.

#syntax:
# def function_name(args):
       #statement blocks
#function_name()

#1.def → keyword used to define a function

#based on the arguments and written value,this user defined function got classified in 4 types
# 1.function without argument and with return value.
# 2.function with argument and without return value.
# 3.function without argument and without return value.
# 4.function with argument and with return value.


## 1.function without argument and with return value.
#Doesn’t take any input, but returns a result.

# def qsp():
#     a=int(input("enter the value of a: "))
#     b = int(input("enter the value of b: "))
#     return(a+b)
# print(qsp())

#return is also type of a function.it execute the output.and store the output in main fuction

# as soon as controller see the def keyword.controller will divide it into 2 parts
# main space and method spcae
# 1.method space: inside of the method space all of the instruction that are present inside of the function will be stord inside of the method space.it holdes some address.and that particular address will be stored inside of main space

#Write a program to extract only string elements from a mixed list and join them using "*".
def ext():
    li=eval(input("enter the list: "))
    out=[]
    if len(li)!=0:
        for i in li:
            if type(i)==str:
                out.append(i)
        return "*".join(out)
    else:
        print("list is empty")
print(ext())

#examples on function without arguments and with return :

#Example 1: Return a greeting message

# def greeting():
#     message="happy birthday"
#     return message
# print(greeting())

#Example 2: Return the current year

# def current_year():
#     year=2025
#     return year
# print(current_year())

#Example 3: Return the largest number (fixed list)

# def largest_number():
#     numbers=[10,20,30,40,100]
#     return max(numbers)
# print(largest_number())

#Example 4: Return a random number?

# import random
#
# def random_number():
#     num=random.randint(1,100)
#     return num
# print(random_number())

#Example 6: Return square of a fixed number

# def square_of_number():
#     n=5
#     return n*n
# print(square_of_number())


#2.function with argument and with return value.

#This type takes input and returns a value.

#example:

# def multiply(a, b):
#     return a * b
# result = multiply(4, 5)
# print("Product:", result)

#example 2:

# def subtraction(a,b): # a=10, b=1
#     return(a-b)       #9
# print(subtraction(10,1))

#no.of actual arguments should be equal to no.of formal arguments
#actual arguments = (10,1)
#formal_arguments = (a,b) that are assigning value

#example-3 add two numbers?

# def add(a,b):
#     return(a+b)
# result=add(2,3)
# print(result)

#example-4: Find square of a number?

# def square(num):
#     return num*num
# result = square(6)
# print(result)

#example-5: Check if number is even or odd

# def check_even_odd(n):
#     if n%2==0:
#         return "even"
#     else:
#         return "odd"
# print(check_even_odd(20))

#Example 6: Find maximum of three numbers?

# def check_max_of_three(a,b,c):
#     if a>b>c:
#         return "a is greater"
#     elif b>a>c:
#         return "b is greater"
#     else:
#         return "c is big"
#print(check_max_of_three(10,20,30))

# ex-7 :Find the sum of all numbers in a list?

# def find_sum(numbers):
#     total=0
#     for i in numbers:
#         total=total+i
#     return(total)
# numbers=[1,2,3,4,5]
# print(find_sum(numbers))

#Example 8: Count even numbers in a list

# def count_even_numbers(numbers):
#     count=0
#     for i in numbers:
#         if i % 2==0:
#             count=count+1
#     return count
# numbers=[2,1,4,6,8]
# print(count_even_numbers(numbers))

#Example 9: Calculate factorial of a number

# def factorial_numbers(num):
#     fact=1
#     for i in range(1,num+1):
#         fact=fact*i
#     return fact
#
# print(factorial_numbers(5))

#10.Given a string s consisting of words and spaces, return the length of the last word in the string
def last_word(s):
    word=s.split()      #words = ["Hello", "World"]
    return len(word[-1])
print(last_word("hello world"))

#3. function with argument and without return

#example 1:

# def fox(a,b):
#     print(a-b)
# fox(12,4)

#4.function without argument and without return

#example-1:

# def my():
#     a=int(input("enter a: "))
#     b=int(input("enter b: "))
#     print(a*b)
# my()


#wap to check whether the number is palindrom are not using function

# def is_palindrom(num):
#     original = num
#     rev = 0
#
#     while num>0:
#         digit = num%10
#         rev = rev*10 + digit
#         num = num//10
#
#     if original == rev:
#         return "palindrom"
#     else:
#         return "not a palindrom"
#
# n=int(input("enter a number: "))
# print(is_palindrom(n))


#Wap to check whether the number is spy or not. Ex: 123→1+2+3=1*2*3

#spy: sum of digits is equal to product of digits

# num=int(input("enter a number: "))
# sum=0
# product=1
# n=num
#
# while num>0:
#     last = num%10
#     sum = sum+last
#     product = product * last
#     num = num//10
#
# if sum == product:
#     print(n, "is a Spy Number")
# else:
#     print(n, "is Not a Spy Number")
#


#Wap to check whether the number is xylem or not. Ex: 1234→1+4=2+3
#xylem means: sum of outer numbers = sum of middle number

#without type casting
# def xylem(num):
#     n = num
#     last = num % 10
#     sum_inner = 0
#     num //= 10
#
#     while num > 9:
#         digit = num % 10
#         sum_inner += digit
#         num //= 10
#     first = num
#     sum_outer = first + last
#
#     if sum_outer == sum_inner:
#         print('xylem')
#     else:
#         print("not")
# xylem(1234)

#same problem with type_casting

# def is_xylem(num):
#     num_str = str(num)
#     digits = [int(d) for d in num_str]
#     sum_outer = digits[0] + digits[-1]
#     sum_inner = sum(digits[1:-1])
#
#     if sum_outer == sum_inner:
#         return "xylem"
#     else:
#         return "Not a Xylem Number"
#
# n = int(input("Enter a number: "))
# print(is_xylem(n))

#wap to check whether the number is armstrong or not

# def armstrong():
#     num = int(input("enter the number: "))
#     c = len(str(num))
#     sum = 0
#     for i in str(num):
#         sum=sum+(int(i)**c)
#     if sum==num:
#         print("armstrong")
#     else:
#         print("not a armstrong")
# armstrong()









