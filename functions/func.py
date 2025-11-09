# def happy_birthday(name, age):
#     print(f"Happy birthday to you {name}")
#     print("Happy birthday to you")
#     print(f"You are {age} years old ")
#     print()


# happy_birthday("Hari", 24)
# happy_birthday("Ram", 40)


# def display_invoice(username, amount, due_date):
#     print(f"Hello {username}")
#     print(f"Your bill of ${amount:.2f} is due: {due_date}")


# display_invoice("Ram", 4000, "2082/02/24")


# def add(x, y):
#     z = x + y
#     return z


# def sub(x, y):
#     z = x - y
#     return z


# def mul(x, y):
#     z = x * y
#     return z


# def div(x, y):
#     z = x / y
#     return z


# print(add(10, 5))
# print(sub(10, 5))
# print(mul(10, 5))
# print(div(10, 5))


# def create_name(first, last):
#     first = first.capitalize()
#     last = last.capitalize()
#     return first + " " + last


# full_name = create_name("sushant", "bastatkoti")
# print(full_name)

# name = "ram"

# # default arguments---used when that arg is omitted make your functionsn more flexible reduces # of args
# # a default value for certain parameters  1.positional, 2.DEFAULT , 3.keyword ,  4.arbitary


# def net_price(list_price, discount=0, tax=0.05):
#     return list_price * (1 - discount) * (1 + tax)


# print(net_price(500))
# print(net_price(500, 0.1, 0.05))
# print(net_price(500, 0.1))


# import time


# def count(end, start=0):
#     for x in range(start, end + 1):
#         print(x)
#         time.sleep(1)
#     print("Done!")


# count(5)


# def count2(start, end=0):
#     for x in range(start, end - 1, -1):
#         print(x)
#         time.sleep(1)
#     print("Done!")


# count2(10)


# keyword arguments


# def hello(gretting, title, name):
#     print(f"{gretting} {title} {name}")


# # positional args are first then only keyword
# hello("hello", name="Sushant", title="Mr.")


# for x in range(1, 11):
#     print(x)

# print("1", "2", "3", sep="-")


# # arbitary arguments

# #  *args = allows you to pass multiple non key args
# #  **kwargs = allows you to pass multiple keyword args
# #  * unpacking operator


# def add(*nums):
#     total=0
#     for num in nums:
#         total+=num
#     return total

# print(f" {add(1,2,3,4)}  is the result of addition")



# #   **kwargs

# def print_address(**kwargs):
#     # print(type(kwargs))
#     for value in kwargs.values():
#         print(value)
#     for key in kwargs.keys():
#         print(key)
#     for key,value in kwargs.items():
#         print(f"{key}: {value}")

# print_address(street=123,city="Kathmandu",state="bagmati",zip="001")



# # args and kwargs

# def shipping_label(*args,**kwargs):
#     for arg in args:
#         print(arg,end=" ")
#     print()

#     if "apt" in kwargs:
#         print(f"{kwargs.get('street')} {kwargs.get('apt')}")
#     elif "pobox" in kwargs:
#          print(f"{kwargs.get('street')} {kwargs.get('pobox')}")
#     else:
#         print(f"{kwargs.get('street')}")

#     print(f"{kwargs.get('city')} {kwargs.get('state')}, {kwargs.get('zip')}")

# shipping_label("Dr.", "Sushant", "Kc",
#                street="123 Fake St.",
#                pobox="po box #1001",
#                city="Kathmandu",
#                state="bagmati",
#                zip="54321"
#                )
        

def add(*nums):
    total=0
    for num in nums:
        total+=num
    return total
           
  
print(add(1,2,3,4,5))
