# multiple inheritance = inherit from more than one parent class C(A,B)

# multilevel inherit = inherit from a parent which inherits from another parent ( c(B) <- B(A) <- A)


class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"this animal {self.name} is eating")

    def sleep(self):
        print(f"this animal {self.name} is sleeping")


class Prey(Animal):
    def flee(self):
        print(f"This animal {self.name} is fleeing")


class Predator(Animal):
    def hunt(self):
        print("this animal   is hunting ")


class Rabbit(Prey):
    pass


class Hawk(Predator):
    pass


class Fish(Prey, Predator):
    pass


rabbit = Rabbit("bugs")
hawk = Hawk("tony")

fish = Fish("Nemo")

hawk.hunt()
fish.flee()
fish.hunt()


fish.sleep()
fish.eat()

rabbit.eat()
rabbit.sleep()
