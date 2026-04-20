#exception handling:

#exception:

#exception is an unotherized even which occurs even during
#program execution and which will stop the flow of execution

#to handle the exception we use 2 keywords:

    # 1.Try
    # 2. Except

#by using that 2 keywords we can handle the exception into 3 ways

    # 1.specific
    # 2.generic
    # 3.default

#-------------------------------------------------------------------------------
#specific exception error handling:

#when user know about the number of error come. and know about the
#type of error then we wil go for specific error handling.

#syntax:

# try:
#     correct program
# except  errorname:
#     solution


#inside try.we should do correct program
#examples:

# try:
#     a=int(input("enter a: "))
#     b=int(input("enter b: "))
#     c=a/b
#     print(c)
# except ZeroDivisionError:
#     print('b cannot be zero')
# except ValueError:
#     print("values are always integer")


#-------------------------------------------------------------------------------------------------

# 2.generic exception handling:

#when user dont know about (type of error  and name of error )as
# an output. then that time user go for generic exception

#example-1:

#To know what error occurred, use the (as e )object.

try:
    num=int(input("enter the number: "))
    print(num**2)
except Exception as e:     # when user don't know what to take as (error name or type of error)
                           #then take this line (Exception as e)
       print(e)
       print('it is done')

#example-2:

try:
    s1=eval(input("enter s1: "))
    s2=eval(input("enter s2: "))
    if len(s1)==len(s2):
        print(s1+s2)
except Exception as e:
    print(e)
    print('done')



# 3.default exception handling:

#If you don’t handle the error, Python will handle it for you
# — this is called default exception handling.

#we have 2 keywords:

   # 1.finally : finally always execute.whether the code is right or wroung.
   # 2. else   : here always else act as TRUE statement block

#basic in if else condition.else is act as  false  statement block
# but when it comes default exception . else act as TRUE statement block.


#example:

try:
    a=int(input("enter a: "))
    b=int(input("enter b: "))
    c=a/b
except Exception as x:   #if error:"except" will work then go to "finally"
    print(x)
    print("its ok")
else:                    #if no error: "else" will work then go to "finally"
    print("output: ",c)
finally:                 #finally always work. whether there is error in code or not.
    print("it is ending here")


#if there is an error in code. then exception will execute after finally will execut

# a=12
#b=0
#c=alb means 12/0

#output:

     # division by zero
     #  its ok
     #  it is ending here

#if there is no error.then else will work then go to finally.

# a=12
#b=3
#c=alb means 12/3

#output:

   # 4.0
   # it is ending here

#-------------------------------------------------------------------------------



