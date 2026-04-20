#map function

#syntax: var = map(fname,collection)
#map function lo eppudu list,tuple ,dict iivi use chese a print cheskovali

#square of the numbers?

'''sqr = lambda n:n**2
coll = [7,9,2]
out = map(sqr,coll)
print(list(out))'''

#or

'''sqr = lambda n:n**2
out=map(sqr,[5,7,9])
print(list(out))'''

#or

'''out = map(lambda n:n**2,[6,8,10])
print(list(out))'''

#or

'''print(list(map(lambda n:n**2,[6,8,10])))'''

#or

li = [1, 2, 3, 4]
out = list(map(lambda x: x*x, li))
print(out)

#2.Use the map() function and a lambda expression to calculate the square of every number in the range 1 to 10 (inclusive). Display the results as a tuple.

# sqr = lambda n: n**2
# out = map(sqr,range(1,11))
# print(tuple(out))

#or

'''print(tuple(map(lambda n:n*n, range(1,11))))'''

#3.Apply the built-in len function using map() to a list of strings [‘my’,’me’,’myself’] to get the length of each string. Display the result as a list.

string=["my","me","myself"]
out = list(map(len,string))
print(out)

#4.Given a string s='hai hello how', split it into words. Use map() and a lambda function to create a new list containing only the first and last character of each word

s='hai hello how'
word=s.split()
out = list(map(lambda a : a[0] + a[-1],word))
print(out)

#5.Use map() and a lambda function to generate a dictionary where the keys are numbers from 1 to 5 and the values are their respective cubes.
num = [1,2,3,4,5]
out = map(lambda n:(n,n**3),num)  #creates tuples like (1,1), (2,8), (3,27)
cube = dict(out)
print(cube)
#-----------------------------------------------------------------------------------------------------------------------------------

#filter():
#syntax: var=filter(fname,collection)

even = lambda n : n%2==0
coll = range(1,21)
var = filter(even,coll)
print(list(var))



#Use filter() and a lambda function to select strings from a user-provided tuple that meet the criteria:
# the string must start with a lowercase letter ('a' through 'z') and end with an uppercase letter ('A' through 'Z'). Display the result as a tuple.?

n = eval(input("enter the tuple value: "))
out = filter(lambda s : s[0].islower() and s[-1].isupper() and type(s)==str,n)
print(tuple(out))

#or

n = eval(input("enter the tuple value: "))
out = filter(lambda s : type(s)==str and "a"<=s[0]<="z" and "A"<=s[-1]<="Z",n)
print(tuple(out))

