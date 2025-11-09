# Iterables= an object/collection that can return its element its element one at  a time, allowing it to be iterated over in a loop


# numbers = [1, 2, 3, 4, 5]

# for num in reversed(numbers):
#     print(num)


# # print 10 through 1
# for x in range(10, 0, -1):
#     print(x, end="-")


# print()
# print(list(reversed(numbers)))


fruits = {"apple", "orange", "banana", "coconut"}

for fruit in fruits:
    print(fruit)


# set cannot be reversed
# for fruit in reversed(fruits):
#     print(fruit)


my_dict = {"A": 1, "B": 2}

for key in my_dict:
    print(key)

for value in my_dict.values():
    print(value)

for key,value in my_dict.items():
    print(f"{key}:{value}")
