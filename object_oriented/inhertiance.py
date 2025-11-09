class Animal:
    def __init__(self, name):
        self.name = name
        self.isalive = True

    def eat(self):
        print(f"{self.name} is eating")

    def sleep(self):
        print(f"{self.name} is sleeping")


class Dog(Animal):
    def sound(self):
        print(f"{self.name} is barking ")


class Cat(Animal):
    def sound(self):
        print(f"{self.name} is meowing ")


class Mouse(Animal):
    def sound(self):
        print(f"{self.name} is sqeeking ")


dog = Dog("Jacky")
cat = Cat("Hero")
mouse = Mouse("MIcky")
print(dog.name)
print(dog.isalive)
print(dog.eat())
print(f"{cat.name} is a nice cat")
print(f"{cat.name} is  alive: {cat.isalive}")

dog.sound()
cat.sound()
mouse.sound()
