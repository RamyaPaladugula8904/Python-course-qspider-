# 1. Print numbers from 1 to n using while loop.
# n=int(input("enter a number: "))
# i=1
# while i<=n:
#     print(i,end=" ")
#     i=i+1

# 2. Find the sum of digits of a given integer.
# n=int(input("enter a integer: "))
# sum=0
# while n>0:
#     digit = n % 10 #remove the last value
#     sum=sum+digit
#     n=n//10
#     print(sum)

# 3. Count the total digits in a number.
# n=int(input("enter a number: "))
# count=0
# while n>0:
#     n=n//10          # remove the last digit
#     count=count+1
#     print("total digits:",count)

# 4. Reverse a given number.
# n=int(input("enter a number: "))
# reverse=0
# while n>0:
#     digit=n%10
#     reverse=reverse*10+digit
#     n=n//10
#     print(reverse)

# 5. Count even digits and odd digits in a number.
# n=int(input("enter a number: "))
# even=0
# odd=0
#
# while n>0:
#     digit=n%10   #give last value
#     if digit % 2 == 0: #check even
#         even=even+1
#     else:
#         odd=odd+1
#     n=n//10   #remove last digit
# print(even)
# print(odd)

# 6. Find the product of digits of a number.
# n=int(input("enter a number: "))
# product=1
# while n>0:
#     digit=n%10
#     product=product*digit
#     n=n//10
# print(product)

# 7. Check whether a number is even or odd.
# n=int(input("enter a number: "))
# i=1
# while i<=1:
#     if n%2==0:
#         print("even")
#     else:
#         print("odd")
#     i=i+1

# 8. Print all even numbers from 1 to 100.
# n=int(input("enter a number: "))
# i=1
# while i<=n:
#     if i % 2 == 0:
#        print(i,end=" ")
#     i=i+1

# 9. Print all odd numbers from 1 to 100.
# n=int(input("enter a number: "))
# i=1
# while i<=n:
#     if i % 2 != 0:
#         print(i)
#     i=i+1

# 10. Find the largest digit in a number.
# n=int(input("enter a number: "))
# largest=0
#
# while n>0:
#     digit=n%10
#     if digit > largest:
#         largest=digit
#     n=n//10
# print(largest)

# 11. Find the smallest digit in a number.
# n = int(input("enter a number: "))
# smallest=9
# while n>0:
#     digit= n%10
#     if digit < smallest:
#         smallest=digit
#     n=n//10
# print(smallest)

# 12. Find the sum of first and last digits of a number.
# n = int(input("enter a number: "))
# last = n%10
#
# while n>=10:
#     n=n//10
# first=n
#
# sum_digits = first+last
# print(sum_digits)

# 13. Print numbers from n to 1 using while loop

# n = int(input("enter a number: "))
# while n>=1:
#     print(n)
#     n=n-1

# 14. Print numbers divisible by both 3 and 5 between 1 and n.
# n = int(input("enter a number: "))
# i = 1
# while i <= n:
#     if i % 3 == 0 and i % 5 == 0:
#         print(i)
#     i=i+1

#15. Count how many numbers between 1 and n are divisible by 7.
# n=int(input("enter a number: "))
# count=0
# i=1
# while i<=n:
#     if i%7==0:
#         count=count+1
#     i=i+1
# print(count)

#16. Input numbers until the user enters 0 and find their sum.
# sum=0
# while True:   #Use an infinite loop (while True) to repeatedly ask for input.
#     n=int(input("enter a number: "))
#     if n==0:
#         break
#     sum=sum+n
# print(sum)


#17. Input numbers until -1 is entered and count how many were positive.
# count=0
# while True:
#     n=int(input("enter a number: "))
#     if n==-1:
#         break
#     count=count+1
# print(count)

#18. Calculate factorial of a number using while loop.
# n=int(input("enter a number: "))
# factorial=1
# i=1
# while i<=n:
#     factorial=factorial*i
#     i=i+1
# print("factorial of number is :",factorial)

#19. Find the average of all digits in a number.
# n=int(input("enter a number: "))
# sum=0
# count=0
#
# while n>0:
#     digit=n%10
#     sum=sum+digit
#     count=count+1
#     n=n//10
# average=sum/count
# print(average)

#20. Check if the sum of digits of a number is even or odd.
# n=int(input("enter a number: "))
# sum=0
#
# while n>0:
#     digit=n%10
#     sum=sum+digit
#     n=n//10
# if sum % 2 == 0:
#     print("even")
# else:
#   print("odd")

#21. Print each character of a string using while loop.
# n=input("enter a number: ")
# i=0
# while i<len(n):
#     print(n[i])
#     i=i+1

#22. Count vowels and consonants in a string.
n=input("enter a number: ")
vowel=0
consonent=0

i=0
while i<len(n):
    if n[i] in "AEIOUaeiou":
        vowel=vowel+1
    else:
        consonent=consonent+1
    i = i+1
print("vowels count :", vowel)
print("consonents count : ", consonent)


