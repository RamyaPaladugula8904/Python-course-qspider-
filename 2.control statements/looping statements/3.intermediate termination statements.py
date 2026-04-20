#INTERMEDIATE TERMINATION STATEMENTS
#when we use this statements?

#whenever user required to stop the loop in between a iteration process.

#there are 3 type:


#1.break:
# it is keyword which helps to teminate loop in b/w the termination process.
#break will totally break the loop

#1.wap to ask the user to enter the proper user name until the user enters the proper user name.
# username="ramya"
# while True:    #infinity loop run until the condition is true
#   n=input("enter the username: ")
#   if n==username:
#       print("username is correct")
#   break

#2.wap to print the initial index of a specific character in a given string
n=input("enter the string: ")
ch=input("enter a character: ")
i=0
while i<len(n):
    if n[i]== ch:
        print(n[i])
        break
    i=i+1

#3.wap to check whether the given number is prime or not
# n=int(input("enter a number: "))
# count=0
# i=1
# while i<=n:
#     if n%i==0:
#         count=count+1
#     if count>2:
#         print("not a prime")
#         break
#     i=i+1
# if count<=2:
#     print("prime")

#continue:
#continue is a keyword that is used to Skip this step and go to the next one.”

#wap to extract all the evne numbers between 1 to 1000 using continue
out=[]
for i in range(1,1001):
    if i%2!=0:
        continue
    out=out+[i]
print(out)

#take 2 variables a='10110110' ,b='11111110' check how many index a value and b value not same
# a = '10110110'
# b = '11111110'
#
# count = 0
#
# for i in range(len(a)):
#     if a[i] == b[i]:
#         continue
#     count += 1
# print(count)

#pass statements:
#we can code without using any statement block
#pass means “do nothing.”
#It is a placeholder that keeps the program running without an error when you don’t want to write any code yet.








