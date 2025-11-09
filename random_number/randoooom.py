import random

# print(dir(random))
# print(help(random))


number = random.randint(1, 6)
print(number)

# for random floating point number betweeen 0 and 1

print(random.random())


low =1 
high=100
print(random.randint(low,high))



options = ("rock","paper","scissors")

print(random.choice(options))


cards = ["2","3","4","5","6","7","8","9","10","J","Q","K"]

random.shuffle(cards)

print(cards)


