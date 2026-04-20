#user define exception:

#A user-defined exception is an error created by the programmer 
# to handle situations that Python does not handle automatically.

# the keyword used for user define exception is:

    # raise

 #example:

class VotingError(Exception):
    pass

age=int(input("enter the age: "))
if age<18:
     raise VotingError("age must be 18+")
else:
    print("eligible")

#example-2:

class NegativeNumberError(Exception):
    pass

num = int(input("Enter number: "))

if num < 0:
    raise NegativeNumberError("Negative numbers are not allowed")

print("Number is:", num)

