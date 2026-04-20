#lambda function:

#it is an anonymas function
#lamda function doesnt have any particular name so it is anonymus function

#syntax-1: var=lambda argments: expression
#syntax-2 : var=lambda args : TSB if conditin else FSB

#where we use lambda function?
#the problems that we can solve with if,if-else

#why we use lambda function
#1.It makes code shorter
#2.No need to write full function using def

#Q.wap to chek number is even or not
'''n=8
if n%2==0:
    print("even")'''

'''n=9
out=(n%2==0)
print(out)'''

#1.wap to chek number is even or not using lambda
even = lambda x: x%2==0
print(even(22))

#2.wap to check the number is divisible by 7
odd =lambda x:x%7==0
print(odd(14))

#3.Write a lambda function named vow that checks if the first letter of a given string s is a vowel

vow = lambda s:s[0] in "aeiouAEIOU"
print(vow("evening"))

#4.write a lambda function named add that accept two arguments a and b.and add them
add = lambda a,b: a+b
print(add(10,20))

#5.define a lambda function named to _che that checks if a given value is present in list li

li = [10, 20, 30, 40]
_che = lambda value, li: value in li
print(_che(20, li))
print(_che(99, li))

#or

_che = lambda value, li: value in li
print(_che(20,[10,20,30,40]))

#6.wap to check the given list have a middle value or not

middle = lambda li : len(li)%2 != 0
print(middle([10,20,30,40,50]))

#this syntax is for if-else
#syntax-2 : var=lambda args : TSB if conditin else FSB

#7.write a lambda function named get that return n+10 if the number n divisible by 5,and return n-10 otherwie

var = lambda n: n+10 if n%5==0 else n-10
print(var(20))
print(var(12))

#8.create a lambda function named pali that return the string s if it is palindrom,otherwise return reverse of s

pali = lambda s : s if s==s[::-1] else s[::-1]
print(pali("mom"))
print(pali("hello"))




