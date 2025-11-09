# collection = single variables used to store multiple values 
# List = [] ordered and changeable . Duplicated ok

# Set ={} unorderd and immutable , but add/remove OK. no duplicates

# Tuple = () orderd and unchangeable duplicate ok. faster




names =["ram","hari","shyam","sunil","abc","def"]
print(names)
print(names[1])
 

names[0]="firstperson"
# till what
print(names[0:2])
print(names[:3])


# to reverse the collection
print(names[::-1])

# fisrt then skip 1 and print another and .......
print(names[::2])


# iterate over collection

for name in names:
  print(name)

sorted_names = sorted(names)
print(sorted_names)

print(dir(names))

# print(help(names))


print(len(names))
print("is the length of names")



# to check in the collection
print("ram" in names)
# now ram is replaced by firstperson

print("firstperson" in names)
print("hari" in names)

names.append("newperson")
print(names)

names.remove("shyam")
print(names)

names.insert(4,"lali")

print(names)
# if in reverse alphabetical order first sort then reverese()

# names.clear()
print(names)

print(names.index("hari"))

print(names.count("gurasnani"))

# 2;33