# 111. WAP to get the following output. S = "python code" Out = {"python": 6, "code": 4}

# s="python code"
# out={ }
# word = s.split()
# for string in word:
#     out[string]=len(string)
# print(out)

#112. WAP to get the following output. S = "python code" Out = {"python": "nohtyp", "code": "edoc"}

# s="python code"
# out={ }
# word = s.split()
# for string in word:
#     out[string]=string[::-1]
# print(out)

#113. WAP to extract all the vowels from each word and store them in a dictionary. S = "keep smiling" Out = {"keep": "ee", "smiling": "ii"

# s="keep smiling"
# out={}
# vowels="aeiouAEIOU"
# word = s.split()       #[keep,smiling]
# for string in word:
#     v=" "    #to store vowels
#     for i in string:
#         if i in vowels:
#            v=v+i
#     out[string]=v
# print(out)

# 114. WAP to extract all words from a string that start and end with the same character

# n="pavap a very good morning pavan"
# word=n.split( )
# for i in word:
#     if i[0] == i[-1]:
#         print(i)

# 115. WAP to replace all spaces in a string with underscores _

# n=input("enter a sring: ")
# new_value=" "
# for i in n:
#     if i==" ":
#         new_value+= "_"
#     else:
#         new_value+=i
# print(new_value)

# 116. WAP to extract all the consonants from a string into a separate variable.

# n=input("enter a string: ")
# vowels ="aeiouAEIOU"
# result=" "
# for i in n:
#     if i not in vowels:
#         result=result+i
# print(result)

#117. WAP to check whether all characters in a string are alphabets or not without using isalpha().

# n=input("enter a string: ")
# isAlphabet = True  ## Assume all are alphabets initially
# for i in n:
#     if (not("a" <= i <= "z" or "A" <= i <= "Z")):
#         isAlphabet = False  #If any character is outside these ranges,
#         break
# if (isAlphabet):
#     print("yes All characters are alphabets.")
# else:
#     print("no All characters are not alphabets.")

# 118. WAP to count how many uppercase letters are present in a string.?
# n=input("enter a string: ")
# count=0
# for i in n:
#     if "A" <= i <= "Z":
#         count=count+1
# print(count)

#119. WAP to extract all numeric characters from a string and convert them into an integer
# n=input("enter a string: ")
# for i in n:
#     if("0"<=i<="9"):
#         print(int(i))     #type casting

#120. WAP to count how many alphabets, digits, and spaces are present in a string?

# n=input("enter a string: ")
# count=0
# count1=0
# count2=0
# for i in n:
#     if("a" <= i <= "z" or "A" <= i <= "Z"):
#         count=count+1
#     elif ("0"<=i<="9"):
#         count1=count1+1
#     elif (i==" "):
#         count2=count2+1
# print(count,count1,count2)


# 121. WAP to get the following output. S = "apple banana orange" Out = {"apple": "ae", "banana":"aaa", "orange": "oae"}

# s = "apple banana orange"
# out={}
# word=s.split()
# vowels="aeiouAEIOU"
# for string in word:
#     v=" "
#     for i in string:
#         if i in vowels:
#             v=v+i
#     out[string]=v
# print(out)

# 122. WAP to form a dictionary where keys are words and values are the number of vowels in that word
# n=input("enter a string: ")
# out={}
# word=n.split()
# vowels="aeiouAEIOU"
# for string in word:
#     count=0
#     for i in string:
#         if i in vowels:
#             count=count+1
#     out[string]=count
# print(out)

#123. WAP to print all words whose length is even in a given string

# n=input("enter a string: ")
# word=n.split()
# for string in word:
#     if len(string)%2==0:
#         print(string)

#Creating a dictionary:

#You can use enumerate() to make a dictionary where:
#key = index
#value = word

# 124. WAP to form a dictionary with key as index and value as word from a string.

n=input("enter a string: ")
word=n.split()
out={}
for index,string in enumerate(word) :
    out[index]=string
print(out)

# 125. WAP to check whether all words in a sentence start with lowercase letters

# n=input("enter a sentence: ")
# word=n.split()
# lower_case = True
# for i in word:
#     if(not("a" <= i[0] <= "z")):
#         lower_case=False
#         break
# if(lower_case):
#     print("yes starting letter of all words  are lower case")
# else:
#     print("not a lower case ")

#126. WAP to find the word having the maximum number of vowels in a string.

# n=input("enter a sentence: ")
# word=n.split()
# vowels="aeiouAEIOU"
#
# max_count=0
# result=" "
#
# for string in word:
#     count=0
#     for i in string:
#         if i in vowels:
#             count=count+1
#
#     if count > max_count:
#         result=string
#         max_count=count
# print(result)


#Program 1: Print Fibonacci series up to n terms

n=int(input("enter a number: "))
a,b=0,1
for i in range(n):
    print (a,end=" ")
    a,b=b,a+b

#wap to check whether the number is spy or not example 123=1+2+3=1*2*3

n=(input("enter a number: "))
sum=0
product=1
for i in n:
    d=int(i)
    sum=sum+d
    product=product*d
if sum==product:
    print("spy")
else:
    print("not spy")
