# List comprehension =  a concise way to create lists in python compact and easier to read than traditional loops
# (expression for value in iterable if condition)-formula


# tradtional way to it
doubles = []

for x in range(1, 11):
    doubles.append(x * 2)

print(doubles)

# by list comprehension method

doublessss = [x * 2 for x in range(1, 11)]
print(doubles)


triples = [y * 3 for y in range(1, 11)]
print(triples)

squares = [x * x for x in range(1, 11)]
print(squares)


fruits = ["apple", "banana", "orange"]


fruits = [fruit.upper() for fruit in fruits]
print(fruits)


# make a new list of fruits
newlist = [fruit[0] for fruit in fruits]
print(newlist)


mix_numbers = [-1, -2, 1, 2, 3, -3, 4, 5]

positive = [num for num in mix_numbers if num >= 0]
print(positive)

negative = [num for num in mix_numbers if num < 0]
print(negative)


even = [num for num in mix_numbers if num % 2 == 0]
print(even)

odd = [num for num in mix_numbers if num % 2 == 1]
print(odd)
