# Inheritance: A child class can be treated as its parent type.

# Duck typing: If an object has the required methods/attributes, it can be used regardless of its actual type ("if it walks like a duck and quacks like a duck, it’s a duck").


class Animal:
    alive = True


class Dog(Animal):
    def speak(self):
        print("Woof")


class Cat(Animal):
    def speak(self):
        print("mew")


class Car:
    def speak(self):
        print("honk")

    alive = False


animals = [Dog(), Cat(), Car()]


for animal in animals:
    animal.speak()
    print(animal.alive )
