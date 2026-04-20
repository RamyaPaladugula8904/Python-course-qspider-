#to do same type of work in multiple times we use looping statements
#for loop is called as self iterate loop.
#

#while loop is  called as user defined loop
#1st step is intialization and last step is updation.this 2 defined by user.so we called it is user defined
#looping as long as condtion is true

#while loop synta :
#initialization means where we need to start the loop
#termination condition: means when u reach particular condition stop loop

# initialization
# while termination condition:
#     statement block
#   updation

#wap to print multiplication table of n
# n=int(input("enter the number: "))
# i=1
# while i<=10:
#     print(n*i)
#     i=i+1

#wap to find sum of n natural numbers
# n=int(input("enter the number: "))
# sum=0
# i=1
# while i<=n:
#     sum=sum+i
#     i=i+1
# print(sum)

#wap to print all the characters of a string
# n=input("enter the string: ")
# i=0  #starting index of any string is 0
# while i<len(n):  # endinging index of string is len(n)
#     print(n[i])
#     i=i+1

#Wap to print all the characters present at even index of a string
# n=input("enter the string: ")
# i=0                 #starting index of any string is 0
# while i<len(n):      ## endinging index of string is len(n)
#     print(n[i])
#     i=i+2

#Wap to extract all the vowels present in a string
# n=input("enter the string: ")
# i=0
# while i<len(n):
#     if n[i] in 'aeiouAEIOU':
#         print(n[i])
#     i=i+1

#Wap to extaract all the even integers present in a tuple at odd index
# n=eval(input("enter the value: "))
# result=()
# i=1
# while i<len(n):
#     if n[i]%2==0:
#         result=result+(n[i],)
#     i=i+2
#     print(result)


#Wap to reverse the given number
# n=int(input("enter a number: "))
# rev=0              #always reverse equal to 0
# while n>0:         #number always greater than 0
#     last = n % 10  # n%10  give last value of a number
#     rev=rev*10+last
#     n=n//10       #remove last value
#     print(rev)

#wap to reverse a string:
# n=input("entert a string: ")
# reverse=" "
# i=len(n)-1
# while i>=0:
#     reverse=reverse+n[i]
#     i=i-1
#     print(reverse)

#Wap to check whether the number is palindrome or not
# n=int(input("enter a number: "))
# reverse=0
# while n>0:
#     last=n%10
#     revrse=reverse*10+last
#     n=n//10
# if n == reverse:
#     print("palinderom")
# else:
#     print("not a palinderom")

#Replace all vowels in a string with “*”.
# text = input("enter the string: ")
# result=" "
# i=0
# while i<len(text):
#     if text[i] in "aeiouAEIOU":
#         result=result+"*"
#     else:
#         result=result+text[i]
#     i=i+1
# print(result)

#remove the duplicate values from the list using while.
# lst = [10, 20, 30, 20, 40, 10, 50, 30]
# duplicates = []
# i = 0
# while i < len(lst):
#    if lst[i] not in duplicates:
#        duplicates.append(lst[i])
#    i += 1
# print("Duplicate elements are:", duplicates)

#Print all duplicate elements in a list
# lst=eval(input('enter the list: '))
# duplicates=[]
# i=0
# while i<len(lst):
#     if lst.count(lst[i])>1 and lst[i] not in duplicates:
#         duplicates.append(lst[i])
#     i+= 1
# print("Duplicate elements are:", duplicates)

