#range()
#syntax: range(startindindex,endingindex,updation)

#definition of for loop : A for loop is used to do the same task again and again for a certain number of times.
#syntax of for loop:

# for i in collection:
#     statement block

#Why for loop is called a self-iterative loop:
# In a for loop, iteration is automatic
# The loop knows when to stop.

#1.Wap to print n natural numbers
# n=int(input("enter the range: "))
# for i in range(1,n+1):
#     print(i)

#2.Wap to print multiplication table for n
# n=int(input("enter the number: "))
# for i in range(1,11):
#     print(n*i)

#3.Wap to print all the characters of a string
# string=(input("enter the string: "))
# for i in string:
#     print((i))

#4.Wap to extract all the vowels present in a string
# n=input("enter the string: ")
# vowels=" "
# for i in n:
#     if i in "AEIOUaeiou":
#         vowels=vowels+i
# print(vowels)

#5.wap to toggled a string
#toggled means sweatching the value
#example:upper to lower or vice versa

# n= input("enter the string: ")
# toggle=" "
# for i in n:
#     if "a"<=i<="z":
#         toggle+=chr(ord(i)-32)  #ord() is used for ascii values and
                                  #chr() → converts ASCII value → character
#     elif "A"<=i<="Z":
#         toggle += chr(ord(i) + 32)
#     else:
#         toggle+=i
# print(toggle)

#wap to extract all the lowercase characters in a string only if the ascii value is even
# n=input("enter a string: ")
# result=" "
# for i in n:
#    if ord(i)%2==0:
#        result+=i
# print(result)

#.Wap to check whether the number is Armstrong or not
# n=int(input("enter a number: "))
# m=len(str(n))
# sum=0
# for i in str(n):
#     sum=sum+ int(i)**m
# print(sum)

#-----------------------------------------------------
# n = int(input("Enter a number: "))
# temp = n
# sum = 0

# find number of digits
# num_digits = len(str(n))

# # using for loop
# for digit in str(n):
#     sum += int(digit) ** num_digits
#
# if sum == temp:
#     print("Armstrong number")
# else:
#     print("Not an Armstrong number")
#

#wap to extract all the non default values from a list.

# list=eval(input('enter the list: '))
# non_default=[]
# default=[0,0.0,0j," ",[],(),set(),{}]
# for items in list:
#     if items not in default:
#         non_default.append(items)
# print(non_default)

#Wap to replace the space by * present in a string
# s=input("Enter a string: ")
# new_value=" "
# for i in s:
#     if i==" ":
#         new_value+="*"
#     else:
#         new_value += i
# print(new_value)

#Wap to check whether the last digit of an integer is even or not
# n=int(input("Enter a number: "))
# last_digit=n%10
# if last_digit %2==0:
#     print('even')
# else:
#     print('odd')


#wap to get the following output. In=’hello’ Out={0:’h’,1:’e’,2:’l’,3:’l’,4:’e’}
# In="hello"
# out={ }
# for i in range(len(In)):
#     out[i]=In[i]
# print(out)

#Wap to get the following output. S=’power star’ Out={‘power’:’rewop’,’star’:’rats’}
# s="power star"
# words=s.split()  #when there is a space between the input we take split to seperate strings
# out={ }
# for i in  words:
#     out[i] = i[::-1]
# print(out)

#S=’hai hello ‘ Out={‘hai’:’ai’,’hello:’eo’}
# s="hai hello"
# word=s.split()
# out={ }
# for i in word:
#     out[i]= i[1:]
# print(out)


#Wap to extract all the string values present in list only if the string is palindrome.
n=eval(input("enter a string: "))
result=[]
for item in n:
    if type(item)==str:
        if item == item[::-1]:
            result.append(item)
print(result)



#wap take input as n=["hello",227,3.4,'last',189,34] and give output as [227, 3.4, 189, 34]

# n=["hello",227,3.4,'last',189,34]
# out=[]
# for i in n:
#     if type(i)==int or type(i)==float:
#         out.append(i)
# print(out)

