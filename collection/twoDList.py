fruits = ["apple", "orange", "banana"]
vegetables = ["carrots","tomatoes"]
meats =["chicken", "fish", "curry"]

groceries = [fruits,vegetables, meats]

print(groceries)
print(groceries[0])

print(groceries[0][0])


for collection in groceries:
  for food in collection:
    print(food, end = " ")
  print()

