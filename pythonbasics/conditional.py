# ternary operator


# temperature = 19 
# how_hot = "Very hot" if temperature>20 else "Cold "
# num1= 5
# num2= 6
# max = num1 if num1>num2 else num2
# min = num1 if num1<num2 else num2

# auth = "member"

# access = "Full access" if auth=="admin" else "LImited access"
# print(max)
# print(min)

# print(access)

# name = input("Enter your full name ")

# lengthofname= len(name)
# print(lengthofname)
# for first occurence
# print(name.find("a"))

# for last occurence 
# print(name.rfind("a"))


# capitalize will only make first letter capital 
# upper will make all letter capital of string


name ="sushant"
print(name.capitalize())
print(name.upper())
print(name.lower())

num = "123"
print(num.isdigit())
# returns true only if all the letters are digit 


# isalpha will return true if all the letters if only alphabets 

alph = "aa1aa"
print(alph.isalpha())


# counting chars in string 

phonenumber = "981-822-2908"

print(f"The count of 2 in {phonenumber} is {phonenumber.count("2")}")

# replace method
phonenumber = phonenumber.replace("-","")
print(f"The new phonenumber after removing - is {phonenumber}")


# to check the available string methods 
print(help(str))
