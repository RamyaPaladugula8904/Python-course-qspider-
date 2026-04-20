# WAP to check which number is greater than other two's with elif
# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# c = int(input("Enter third number: "))
#
# if a > b > c:
#     print(a, "is the greatest number")
# elif b > a > c:
#     print(b, "is the greatest number")
# else:
#     print(c, "is the greatest number")

# Wap to check whether the given integer is single digit or two digits or three digits or more than three digits.
# n=int(input("enter the number: "))
# if n>=0 and n<10:
#     print("single digit")
# elif n>=10 and n<100:
#     print("2 digit")
# elif n>=99 and n<1000:
#     print("3 digit")
# else:
#     print("greater than 3 digit number")

# Create a grading system that takes a score and returns: A (90-100), B (80-89), C (70-79), D (60-69), F (<60) using elif.

# score = int(input("enter the number: "))
# if score >= 90 and score <= 100:
#     print("A")
# elif score >= 80 and score <= 89:
#     print("B")
# elif score >= 70 and score <= 79:
#     print("c")
# elif score >= 60 and score <= 69:
#     print("d")
# elif score < 60:
#     print('f')
# else:
#     print("none of the above")

# Create a program that tells if a person is child (0-12), teenager (13-19), adult (20-59), or senior (60+) using elif.
# age=int(input("enter the value: "))
# if age>=0 and age<=12:
#     print("child")
# elif age>=13 and age<=19:
#     print("teeneger")
# elif age>=20 and age<=59:
#     print("adult")
# elif age >= 60:
#     print("senior")
# else:
#     print("none of the above")

#wap to print "fizz' if the given number is multiple of 3 print "buzz" if the number is multiple of 5 and print "fizzbuzz" if number is multiple of bothe 3 and 5.
# n=int(input("enter the number: "))
# if n%3==0 and n%5==0:
#     print("fizzbuzz")
# elif n%5==0:
#     print("buzz")
# elif n%3==0:
#     print("fizz")
# else:
#     print("none of the above")

#same question another way
# n=int(input("enter the number: "))
# if n%15==0:
#     print("fizzbuzz")
# elif n%5==0:
#     print("buzz")
# elif n%3==0:
#     print("fizz")
# else:
#     print("none of the above")

#wap to check the given points are lying in which quadrant
# x=int(input("enter the number: "))
# y=int(input("enter the number: "))
# if x>0 and y>0:
#     print("1st quadrant")
# elif x>0 and y<0:
#     print("2nd quadrant")
# elif x<0 and y>0:
#     print("3rd quadrant")
# elif x < 0 and y < 0:
#     print("3rd quadrant")
# else:
#     print("none of the above")

#when we called the year as leap year ?

# year=int(input("enter the number: "))
# if year%400==0:
#     print("it is leap year")
# elif year%100==0:
#     print("not a leap year")
# elif year%4==0:
#     print("leap year")
# else:
#     print("exit")

#Consider a character input if it is uppercase convert it into lowercase, if it is
# lowercase convert it into uppercase, if it is digit print the reminder when  it is
# divided by 3 else if it is special character print it’s ASCII value.

# ch=input("entert the character: ")
# if "A"<=ch<="z":
#     print(chr(ord(ch)+32))
# elif "a"<ch<="z":
#     print(chr(ord(ch)-32))
# elif "0"<=ch<="9":
#     print(ord(ch)%3)
# else:
#     print(ord(ch))

#Write a program that determines the type of triangle based on three sides (equilateral,
# isosceles, scalene) using elif.
# side1=int(input("entert the value: "))
# side2=int(input("entert the value: "))
# side3=int(input("entert the value: "))
#
# if side1==side2==side3:
#     print("equi triangle")
# elif side1==side2 or side2==side3 or side3==side1:
#     print("isosceles triangle")
# else:
#     print("scalene triangle")












