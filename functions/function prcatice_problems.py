#121. 122. Write a function is_strong(num) to check whether a number is Strong or not.
 #(Strong number → sum of factorial of digits = number itself)
 #Example: 145 → 1! + 4! + 5! = 145

def is_strong(num):
    original=num
    sum=0

    def factorial(n):
        fact=1
        for i in range(1,n+1):
            fact=fact+1
        return fact

    while num>0:
        digit=num%10
        sum=sum+factorial(digit)
        num=num//10

    if sum==original:
        return "true"
    else:
        return "false"

number = int(input("Enter a number: "))
if is_strong(number):
    print(number, "is a Strong Number")
else:
    print(number, "is NOT a Strong Number")







