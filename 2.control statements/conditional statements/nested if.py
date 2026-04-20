#nestedif: if statement inside another if statements is called neste if.
# after execute of 1st if it execute 2nd if

#to check the id and password is correct or not
# username="ramya"
# password='123'
# p=input("enter the username: ")
# q=input("enter the password: ")
# if p==username:
#     if q==password:
#         print("login successfully")
#     else:
#         print("wrong password")
# else:
#     print("invalid username")

#Write a program to find the largest of three numbers using nested if.
# a= int(input("enter the number: "))
# b= int(input("enter the number: "))
# c= int(input("enter the number: "))
#
# if a>b:
#     if a>c:
#         print(a)
#     else:
#         print(c)
# elif b>a:
#     if b>c:
#         print(b)
#     else:
#         print(c)


#Write a program to check if a number is even or odd, and if even, check whether it is divisible by 4.
# n=int(input("enter the number: "))
# if n%2==0:
#     print("n is even")
#     if n%4==0:
#         print("n is divisible by 4")
# else:
#     print("n is odd")
#

# Write a program to check if a number is positive, negative, or zero, and if positive, check if it’s greater than 100.
# number=int(input("enter the number: "))
# if number>0:
#     print("positive")
#     if number>100:
#         print("greater than 100")
#     else:
#         print("not greter than 100")
# elif number<0:
#     print("negative")
# else:
#     print("zero")

#Write a program to check whether a year is a leap year using nested if.
# year=int(input("enter the year: "))
# if year%4==0 and year%400==0 and year%100==0:
#     print("leap year")
# elif year%4==0 and year%100==0:
#     print("not a leap year")
# elif year%4==0:
#     print("LP year")
# else:
#     print("not a leap year")

# Write a program to input marks and determine whether the student has passed, and if passed, whether the grade is first division (marks ≥ 60).
# marks=int(input("enter the number: "))
# if marks>40:
#     print("pass")
#     if marks>=60:
#         print("first grade")
#     else:
#         print("not 1st grade")
# elif marks<40:
#     print("fail")

#Write a program to input a character and check whether it is an alphabet, and if it is, check whether it is uppercase or lowercase.
# chr=input("enter the character: ")
# if("a"<=chr<="z" or "A"<=chr<="Z"):
#     print("alphabet")
#     if("a"<=chr<="z"):
#         print("lower case")
#     else:
#         print("upper case")
# else:
#     print("not a alphabet")


#Write a program to input three sides of a triangle and check if they form a triangle. If yes, check whether it is equilateral, isosceles, or scalene.
# side1= int(input("enter the number: "))
# side2= int(input("enter the number: "))
# side3= int(input("enter the number: "))

#Write a program to input an integer and check whether it’s positive or negative. If positive, check if it’s a single-digit number or not.
# n=int(input("enter a number: "))
# if n>0:   #print positive
#     if 0<=n<=9:
#         print("single digit")
#     else:
#         print("not a single digit")
# else:
#     print("negative number")

#------------------------------------------------------------------------------------------------------------
# n=eval(input("enter the value: "))
# if type(n)==list:
#     if len(n)%2==0:
#         print("even length list")
#     else:
#         print("odd length list")
# else:
#     print("not a list")


#Write a program to input a number and check if it’s divisible by 5. If it is, check whether it’s also divisible by 10
# n=int(input("enter the number: "))
# if n%5==0:
#     if n%10==0:
#         print("it is divisible by 10")
#     else:
#         print("not divisible by 10")
# else:
#     print("not divisible by 10")


#Wap to check whether the character is vowel or consonant
# n=eval(input("enter the character: "))
# if type(n)==str:
#     if n in "AEIOUaeiou":
#         print("vowel")
#     else:
#         print("consonent")
# else:
#     print("not a string")

#Write a program to input marks and determine whether the student has passed.pass mark 30, and if passed, whether the grade is first division (marks ≥ 60).
# marks=int(input("enter the value: "))
# if marks>30: #student pass
#     if marks>=60:
#         print("pass with 1st division")
#     else:
#         print("pass but not in 1st division")
# else:
#     print("student fail")



