# dictionary = a collection of key:value pairs ordered and changeable. No duplicates

capitals = {"USA": "Washington D.C.", "India": "New Delhi", "china": "Beijing"}

# print(dir(capitals))
# print(help(capitals))


print(capitals.get("USA"))

if capitals.get("India"):
    print("that capital exists")
else:
    print("that capital does not exists")


capitals.update({"Germany": "Berlin"})
print(capitals)

capitals.update({"India": "Mumbai"})
print(capitals)

capitals.pop("china")
print(capitals)


# to pop the latest item
capitals.popitem()
print(capitals)


keys = capitals.keys()

for key in keys:
    print(key)



values  = capitals.values()
print(values)

for value in values:
    print(value)


# to see the list of key value pairs
items =capitals.items()
print(items)


# to iterate the key value pairs in the dictionary
for key,value in capitals.items():
    print(f"{key}:{value}")