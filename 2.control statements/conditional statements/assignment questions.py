# 1.Write a program to check if a number is positive or negative.
# n=int(input("enter the value: "))
# if n>0:
#     print("number is positive")
# else:
#     print("number is negative")
#
# 2.Write a program to check if a number is even or odd.
# n=int(input("enter the value: "))
# if n%2==0:
#     print("even")
# else:
#     print("odd")
#
# 3.Check whether a given number is divisible by 5 or not.
# n=int(input("enter the value: "))
# if n%5==0:
#     print("divisible by 5")
# else:
#     print("not divisible by 5")
#
# 4.Write a program to find the greater of two numbers.
# a=int(input("enter the value: "))
# b=int(input("enter the value: "))
# if a>b:
#     print("a is greater")
# else:
#     print("b is greater")
#
# 5.Check whether a number is zero, positive, or negative.
# n=int(input("enter the value: "))
# if n==0:
#     print("zero")
# elif n>0:
#     print("positive")
# else:
#     print("negative")
#
# 6.Check if a number is divisible by both 3 and 5.
# n=int(input("enter the value: "))
# if n%3==0 and n%5==0:
#     print("divisible by both the numbers")
# else:
#    print("not divisible")
#
# 7.Find whether a number is divisible by 7 or not.
# n=int(input("enter the value: "))
# if n%7==0:
#     print("divisible by 7")
# else:
#    print("not divisible")
#
# 8.Write a program to check if a person is eligible to vote (age ≥ 18).
# age=int(input("enter the value: "))
# if age>=18:
#     print("eligible for vote")
# else:
#     print("not eligible")
#
# 9.Check whether a number is a single-digit or double-digit number.
# number=int(input("enter the value: "))
# if 0<=number<=9:
#     print("single digit")
# else:
#     print("double digit")
#
# 10.. Write a program to find the maximum of three numbers using if-else.
# a=int(input("enter a 1st number: "))
# b=int(input("enter a 2nd number: "))
# c=int(input("enter a 3rd number: "))
# if a>=b and a>=c:
#     print("a is max")
# elif b>=a and b>=c:
#     print("b is max")
# else:
#     print("c is max")
#
# 11. Check whether a year is a leap year or not.
# year=int(input("enter the year: "))
# if year%4==0 and year%100==0 and year%400==0:
#     print("leap year")
# elif year%4==0 and year%100==0:
#     print("not a leap year")
# elif year%4==0:
#     print("this is alse a leap year")
#
#
# 12. Write a program to check if a number is within a given range (10–50).
# n=int(input("enter the year: "))
# if 10<=n<=50:
#     print("number is in between range")
# else:
#      print("not in between in range")
#
# 13.Write a program to check whether a character is a vowel or consonant.
# n=input("enter the charcter: ")
# if n in 'aeiouAEIU':
#     print("vowel")
# else:
#     print("consonent")
#
# another method using nested if
# n=eval(input("enter the character: "))
# if type(n)==str:
#     if n in 'aeiouAEIOU':
#         print("vowel")
#     else:
#         print("consonent")
# else:
#     print("not a string")
#
# 14. Check whether a number is odd, even, or zero.
# n=int(input("enter the number: "))
# if n==0:
#     print("zero")
# elif n%2==0:
#     print("even")
# else:
#     print("odd")
#
# 15. Write a program to find the absolute value of a number.
# absolute value: means +ve vesion of a number
#
# number=int(input("enter the number: "))
# if number<0:
#     number = -(number)
#     print("absolute")
# else:
#     print("not absolute")
#
# 16. Check if a person is child (age <13), teen (13–19), or adult (≥20).
# age=int(input("entert a number: "))
# if age<13:
#     print("child")
# elif age>=13 and age<=19:
#     print("teen")
# elif age>=20:
#     print("adult")
# else:
#     print("none of the above")
#
# 17. Check whether a number is prime or not (basic method using if-else only).
# num = int(input("Enter a number: "))
# if num<=1:
#     print("not a prime")
# elif num in (2,3,5,7):
#     print("prime")
# elif (num%2==0 or num%3==0 or num%5==0 or num%7==0 ):
#     print("not a prime")
# else:
#     print("prime number")
#
# 18. Write a program to check if a character is an uppercase letter, lowercase letter, or digit.
# char=input("enter the character: ")
# if ("a"<=char<="z" ):
#     print("lower case")
# elif("A"<=char<="Z"):
#     print("uppercase")
# elif not("a"<=char<="z" and "A"<=char<="Z"):
#     print("digit")
# else:
#     print("not alphabet and digit")
#
# 19. Write a program to check if a number is divisible by 2, 3, or both.
# n=int(input("enter the number: "))
# if n%2==0 and n%3==0:
#     print("divisible by both")
# elif n%2==0:
#     print("divisible by 2")
# elif n%3==0:
#     print("divisible by 3")
# else:
#     print("not divisible")
#
# 20. Check whether the last digit of a number is even or odd.
# n=int(input("enter the number: "))
# last_digit = n%10          #input ne 10 tho divide chesthe last digit vasthadi
# if last_digit%2==0:        # vachina last digit ne 2 tho divide chesthe rem==0 iithey even
#     print("lastdigit is even")
# else:
#     print("odd")
#
# 21. Write a program to check if a number is a multiple of 4 but not 8.
# number=int(input("enter the number: "))
# if number%4==0:
#     if number%8 != 0:
#         print("number multiple  of 4 but not 8")
#     else:
#         print("divisible by 8 invalid")
# else:
#     print("not multiple of  4")
#
# 22. Check whether a given character is a special character or not.
# char=input("enter the character: ")
# if not("a"<=char<="z" or "A"<=char<="B" or "0"<=char<="9"):
#     print("special character")
# else:
#     print("not a special character")
#
# 23. Write a program to check if a triangle is valid based on its angles.
# a1=float(input("enter the angles: "))
# a2=float(input("enter the angles: "))
# a3=float(input("enter the angles: "))
# if a1+a2+a3==180 and a1>0 and a2>0 and a3>0:
#     print("triangle")
# else:
#     print("not a triangle")
#
# 24. Determine the type of triangle (equilateral, isosceles, scalene).
# a1=int(input("enter the value: "))
# a2=int(input("enter the value: "))
# a3=int(input("enter the value: "))
# if (a1==a2==a3):
#     print("equilater triangle")
# elif a1==a2 or a2==a3 or a3==a1:
#     print("isosceles")
# else:
#     print("scalen")
#
# 25. Write a program to compare two strings and check if they are equal.
# str1=input("enter the sring: ")
# str2=input("enter the sring: ")
# if str1==str2:
#     print("equal")
# else:
#     print("not equal")
#
# 26. Check if a given number is even and positive, or odd and negative.
# n=int(input("enter the number: "))
# if n>0 and n%2==0:
#     print("even and positive")
# else:
#     print("odd")
#
# 27. Write a program to check whether the sum of two numbers is even or odd.
# num1=int(input("enter the number: "))
# num2=int(input("enter the nuber2: "))
# if (num1+num2)%2==0:
#     print("even")
# else:
#     print("odd")
#
# 28. Write a program to find whether a given number is greater than 100 and divisible by 5.
# n=int(input("enter the number: "))
# if n%5==0 and n>100:
#     print("true")
# else:
#     print("false")
#
# 29. Check whether a student passed or failed, given marks and pass mark = 40.
# marks=int(input("enter the marks: "))
# if marks>=40:
#     print("pass")
# else:
#     print("fail")
#
# 30. Write a program to find the grade of a student based on marks:
#  90–100 → A
#  80–89 → B
#  70–79 → C
#  60–69 → D
#  Below 60 → Fail
#
# marks=int(input("enter the number: "))
# if 90<=marks<=100:
#     print("A grade")
# elif 80<=marks<=89:
#     print("B grade")
# elif 70<=marks<=79:
#     print("C grade")
# elif 60<=marks<=69:
#     print("D grade")
# elif marks<60:
#     print("fail")
# else:
#     print("none of the above")
#
# 31. Check if a given year is a century year or not.
# year=int(input("enter the year: "))
# if year%100==0:
#     print("century year")
# else:
#     print("not a century year")
#
# 32. Check if a given character is alphabetic or numeric.
# n=input("enter the value: ")
# if ("a"<=n<="z" or "A"<=n<="Z"):
#     print("alphabet")
# elif (n>"0" or n<"0"):
#     print("numeric")
# else:
#     print("special character")
#
# 33. Write a program to find whether the entered number is smallest or largest among three numbers.
#
# a=int(input("enter the number: "))
# b=int(input("enter the number: "))
# c=int(input("enter the number: "))
# if a>b:
#     if a>c:
#         print("A is large")
# elif b>c:
#     print("B is large")
# else:
#     print("c is large")
# if a<b:
#     if a<c:
#         print("a is small")
# elif b<c:
#     print("b is small")
# else:
#     print("c is small")
#
#
# 34. Check whether the entered string has even or odd length.
# n=input("enter the string: ")
# if len(n)%2==0:
#     print("even length")
# else:
#     print("odd length")
#
# 35. Write a program to check whether the sum of digits of a number is even or odd.
# n=int(input("enter the number: "))
# a=n//100
# b=(n//10)%10
# c=n%10
# sum_digit=a+b+c
# if (sum_digit) % 2==0:
#     print("even")
# else:
#     print("odd")
#
# 36. Check if a number lies between 100 and 999.
# n=int(input("enter the number: "))
# if 100<=n<=999:
#     print("number lies between 100 and 999")
# else:
#     print("not lie in between")
#
# 37. Write a program to check if two numbers have the same last digit.
# number1=int(input("enter the number: "))
# number2=int(input("enter the number: "))
#
# last1=number1 % 2
# last2=number2 % 2
#
# if last1==last2:
#     print("same last digit")
# else:
#     print("not same")

# 38. Write a program to check whether a number is positive and even, positive and odd, or negative.
# n=int(input("enter a number: "))
# if n>0 and n%2==0:
#     print("even and positive")
# elif n>0 and n%2!=0:
#     print("positive and odd")
# else:
#     print("negative")

# 39. Write a program to find whether a character is a vowel, consonant, or non-alphabetic character.
# n=input("enter a character: ")
# if ("A"<=n<="Z" or "a"<=n<="z"):
#     if n in "AEIOUaeiou":
#         print("vowel")
#     else:
#         print("consonent")
# else:
#     print("non-alphabetic")

# 40. Check whether the first and last digits of a number are the same.
# num1=int(input("enter a number: "))
# num2=int(input("enter a number: "))
# last1 = num1%10
# last2 = num2%10
#
# if last1==last2:
#     print("same")
# else:
#     print("different")

# 41. Write a program to check if the entered password matches the correct password.
# correct_password = "abc@123"
# new_password = input("enter the password: ")
#
# if new_password == correct_password:
#     print("password match")
# else:
#     print("password not match")

# 42. Write a program to check if a given three-digit number is an Armstrong number.

# An Armstrong number is a number that is equal to the sum of its own digits each raised to the power of the number of digits.
# example: 153 = (1**3) + (5**3) + (3**3)

# n=int(input("enter a 3 digit number: "))
# a = n//100
# b = (n//10)%10
# c = n%10

# result = ((a**3)+(b**3)+(c**3))
# if n==result:
#     print("armstrong number")
# else:
#     print("not armstrong")

# 43. Check whether the sum of three sides can form a triangle.
# sum of 2 sides greater than 3rd side it form a triangle

# side1 = int(input("enter a number: "))
# side2 = int(input("enter a number: "))
# side3 = int(input("enter a number: "))
#
# if (side1 + side2 > side3) and (side1 + side3 > side2) and (side2 + side3 > side1):
#     print("triangle")
# else:
#     print("not a triangle")

# 44. Write a program to check if a year is a leap year using nested if.
# year=int(input("enter the year:  "))
# if year % 4 == 0:
#     if year % 100 == 0:
#         if year % 400 == 0:
#             print("Leap year")
#         else:
#             print("Not a leap year")
#     else:
#         print("Leap year")
# else:
#     print("Not a leap year")

# 45. Write a program to classify a temperature as "Cold", "Warm", or "Hot".
# n=float(input("enter a number: "))
# if n<15:
#     print("cold")
# elif 15<=n<=30:
#     print("warm")
# else:
#     print("hot")
#


