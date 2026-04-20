
#syntax: [value for var in collection if condition]

# 1.Generate a list of cubes of numbers from 1 to 30.

cubes = [i**3 for i in range(1,31)]
print(cubes)

#2. Create a list of numbers between 1–200 that are divisible by 7 but not 5.

result = [i for i in range(1, 201) if i % 7 == 0 and i % 5 != 0]
print(result)

#3. Given a string, generate a list of all characters except vowels.

s = "Hello WORLD"
result = [ch for ch in s if ch not in "aeiouAEIOU"]
print(result)

#4.Create a list of words from a sentence that start with a vowel.

sentence = "Apple is on the orange umbrella"
words = [word for word in sentence.split() if word[0] in "aeiouAEIOU"]
print(words)

#5. From a list of integers, create a list containing only the negative numbers.

numbers = [10, -3, 5, -20, 7, -1, 0]
negatives = [i for i in numbers if i < 0]
print(negatives)

#6. Given a list of names, generate a list of names that end with the letter ‘a’.

names = ["Ramya", "Anita", "Rohit", "Sita", "Kiran", "Meera"]
result = [name for name in names if name.lower().endswith('a')]
print(result)

#7. Convert each word in a sentence to uppercase using list comprehension.

sentence = "python list comprehension is easy"
result = [word.upper() for word in sentence.split()]
print(result)

#8.. Create a list of tuples (word, length) for each word in a sentence.

sentence = "Python list comprehension is powerful"
result = [(word, len(word)) for word in sentence.split()]
print(result)

#--------------------------------------------------------------------------------------------------------------------------

# 1.Generate a list of all consonants in a string

sentence = "hello world"
result = [ch for ch in sentence if ch not in "aeiouAEIOU"]
print(result)

# 2. From a list of numbers, generate a list that contains "Positive", "Negative", or
# "Zero" for each number.

#syntax: [TSB if condition else FSB for var in collection]

numbers = [3, -1, 0, 12, -7, 0]
result =  ["positive" if n>0 else "negative" if n<0 else "zero" for n in numbers]
print(result)

#3. Create a multiplication table of 5 using list comprehension.

table = [5*i for i in range(1,11)]
print(table)

#4. From a list of strings, generate a list containing only palindromes.

list = ["madam", "apple", "racecar", "level", "python", "noon"]
result = [i for i in list if i==i[::-1]]
print(result)

# 5. Given a number N, create a list of factorial values from 1 to N.

N=5
fact = 1
factorials = [fact := fact * i for i in range(1, N+1)]
print(factorials)

#6. Generate a list of all words in a sentence that contain the letter ‘o’.

sentence = "Hello world, Python is awesome"
words = [i for i in sentence.split() if 'o' in i]
print(words)

#7.  From a list of sentences, extract the first word of each.

sentences = [ "Hello world","Python is fun",]
first_words = [sentence.split()[0] for sentence in sentences]
print(first_words)

#8. Create a list of characters from a string whose ASCII value is even.

text = "Hello World"
even_ascii_chars = [ch for ch in text if ord(ch) % 2 == 0]
print(even_ascii_chars)

#9.  Generate a list that contains the sum of digits of each number in a list.

numbers = [123, 45, 6, 789]
sum_of_digits = [sum(int(digit) for digit in str(num)) for num in numbers]
print(sum_of_digits)

#10.  Create a list of all unique characters in a string.

text = "hello world"
seen = set()
unique_chars = [i for i in text if not (i in seen or seen.add(i))]
print(unique_chars)

#11.  Create a list of all sublists of a list that have even length.

lists = [[1, 2], [3, 4, 5], [6, 7, 8, 9], [10], [11, 12, 13, 14, 15, 16]]

even_length_sublists = [sublist for sublist in lists if len(sublist) % 2 == 0]
print(even_length_sublists)


#12. Generate a list that contains square of numbers only if the number is odd, otherwise keep the number as it is.

numbers = [1, 2, 3, 4, 5, 6]
result = [n**2 if n % 2 != 0 else n for n in numbers]
print(result)








