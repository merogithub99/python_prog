# object = a bundle of related attributes (variables) and methods (functions)  eg : phone, cup ,book
# we need a class to create any objects
# class= (blueprint) used to design the structors and layout of an object

from car import Car

car1 = Car("Mustang", 2024, "red", False)
car2 = Car("Ford", 2025, "red", True)
car3 = Car("Corvette", 2023, "white", False)

print(car1.color)
print(car3.color)

car1.drive()
car1.stop()
car2.drive()
car2.stop()

car1.describe()
