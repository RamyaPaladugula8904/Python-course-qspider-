#Wap to get the following output. In=[‘hello’,227,3.4,’last’,189,34] Out=[722,981,43]

In = ['hello',227,3.4,'last',189,34]
out = []

for item in In:
    if type(item)==int:
       n=int(item)

       rev = 0
       while n>0:
         rev=rev*10+n%10
         n=n//10
       out.append(rev)
print(out)

#or

In = ['hello',227,3.4,'last',189,34]
out=[]
for item in In:
    if type(item)==int:
        reverse = int(str(item)[::-1])
        out.append(reverse)
print(out)

#---------------------------------------------------------------------------------------------------------------------

# 111. WAP to get the following output. s = "python code" Out = {"python": 6, "code": 4}

s = "python code"
out={ }
word = s.split()
for string in word:
    out[string]=len(string)
print(out)

# 112. WAP to get the following output. s = "python code" Out = {"python": "nohtyp", "code": "edoc"}

s = "python code"
out={}
word=s.split()
for string in word:
    out[string]=string[::-1]
print(out)

#113. WAP to extract all the vowels from each word and store them in a dictionary. S = "keep smiling" Out = {"keep": "ee", "smiling": "ii"}

s = "keep smiling"
out={ }
vowels = "aeiouAEIOU"
word = s.split()
for string in word:
    v=" "
    for i in string:
        if i in vowels:
            v=v+i
        out[string]=v
print(out)

# 114. WAP to extract all words from a string that start and end with the same character

#n=input("enter a string: ")
n="pavanp is my friendf"
word=n.split()
for i in word:
    if i[0]==i[-1]:
        print(i)

# 115. WAP to replace all spaces in a string with underscores _
n='my name is ramya'
new = " "
for i in n:
    if i==" ":
        new = new + "_"
    else:
         new+=i
print(new)

#116.WAP to extract all the consonants from a string into a separate variable.

n="hi how are you"
vowels="aeiouAEIOU"
for i in n:
    if i not in vowels:
     print(i,end="")

print("next question answer")

# 117. WAP to check whether all characters in a string are alphabets or not without using isalpha().

n="all character in a string is alphabet or not"
isalphabet = True
for i in n:
    if(not("a"<=i<="z" or "A"<=i<="Z")):
        isalphabet=False
        break
if(isalphabet):
    print("yes all are alpha")
else:
    print("no not alpha")

#118. WAP to count how many uppercase letters are present in a string
n="HI MY NAME IS ramya"
count=0
for i in n:
    if("A"<=i<="Z"):
        count=count+1
print(count)

# 119. WAP to extract all numeric characters from a string and convert them into an integer.

n="1,2,3,4,5,6,7,8"
for i in n:
    if("0"<=i<"9"):
        print(int(i),end=",")

print("finish this question")

# 120. WAP to count how many alphabets, digits, and spaces are present in a string

n="hello 123 howe are"
count=0
count1=0
count2=0
for i in n:
    if("a"<=i<="z"):
        count=count+1
    elif("0"<=i<="9"):
        count1=count1+1
    elif(i==" "):
        count2=count2+1
print(count,count1,count2)

# 121. WAP to get the following output. S = "apple banana orange" Out = {"apple": "ae", "banana":"aaa", "orange": "oae"}

s = "apple banana orange"
out={}
vowels="aeiouAEIOU"
word=s.split()
for string in word:
    v=" "
    for i in string:
        if i in vowels:
            v=v+i
    out[string]=v
print(out)

#122. WAP to form a dictionary where keys are words and values are the number of vowels in that word.
s = "apple banana orange"
out={}
word=s.split()
vowels="aeiouAEIOU"
for string in word:
    count=0
    for i in string:
        if i in vowels:
            count=count+1
    out[string]=count
print(out)

# 123. WAP to print all words whose length is even in a given string
n="apple banana orange"
word=s.split()
for string in word:
    if len(string)%2==0:
        print(string)

#124. WAP to form a dictionary with key as index and value as word from a string
n="apple banana orange"
out={}

