# super()= function used in child class to call methods from a parent class (superclass) that allows you to extend the functionality of the inherited methods.


class Shape:
    def __init__(self, color, filled):
        self.color = color
        self.filled = filled

    def type(self, name):
        print(
            f"type of shape  is {name} and is {'filled' if self.filled else 'not filled'} "
        )


class Circle(Shape):
    def __init__(self, color, filled, radius):
        super().__init__(color, filled)
        self.radius = radius
        super().type("circle")

    def describe(self):
        super().type("circle")
        print(f"It is circle with an area of {3.14 * self.radius * self.radius}")


class Square(Shape):
    def __init__(self, color, filled, width):
        super().__init__(color, filled)
        self.width = width
        super().type("square")


class Triangle(Shape):
    def __init__(self, color, filled, width, height):
        super().__init__(color, filled)
        self.width = width
        self.height = height


circle = Circle(color="red", filled=False, radius=2.5)
print(circle.color)
print(circle.filled)
print(circle.radius)


print()
square = Square(color="white", filled=True, width=5)

print(square.color)
print(square.filled)
print(square.width)


circle.type("circle")
square.type("square")


print()

circle.describe()
