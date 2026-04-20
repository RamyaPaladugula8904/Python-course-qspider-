#iterator

#iterator is a process of iteration through a collection to get the value

#iterator:it is a function which is used to do iteration
#ther are 2 types of iteration

  #1.built in iteration (for)
  #2. user define iteration (while)

#l=[10,20,30]---->link list

# ------------------------------------
# |preverse address|value|next address|
# -----------------------------------


#iter() : it will point to the first address
#next() : it will point to the pointed address value then it will help to next address

#syntax:

# i=iter(l)  #i=0x11 updated to 0x22 again update 0x33
# next(i)    # it will print 10 then it will point to next address
# next(i)
# next(i)
# [10,20,30]


#example:

li=[11,22,33,44,55]
i=iter(li)
print(next(i))
print(next(i))
print(next(i))
print(next(i))
print(next(i))

#example:

s="ramya"
i=iter(s)
print(next(i))
print(next(i))
print(next(i))
print(next(i))
print(next(i))


#example

li=("hi",1,2,3,"hello")
i=iter(li)
print(next(i))
print(next(i))
print(next(i))
print(next(i))
print(next(i))

#example

li={22,22,22,33,44}
i=iter(li)
print(next(i))
print(next(i))
print(next(i))
print(next(i))
print(next(i))

#example:

li={"a":1,"b":2,"c":3}
i=iter(li)
print(next(i))
print(next(i))
print(next(i))
