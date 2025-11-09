# variable scope = where a variable is visible and accessible
# scope resolution = (LEGB) local - enclosed -global - built in


# def func1():
#     a = 1
#     print(a)


# def func2():
#     a = 5
#     print(a)


# func1()
# func2()


# ENCLOSED vars
# function inside function
def f1():
    x = 2
    print(x)

    def f2():
        print(x)

    f2()


f1()


# global scope =outside function that can be used by anybody



# built in 

from math import e 

def fun1():
    print(e)

e=3
fun1()

# here program will take e's value 3 becuase it will first look for local vars according to LEGB order

# math's e value is built in value  and that is last in order 

