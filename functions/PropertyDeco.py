# Property = Decorator used to define a method as a property (it can be access like an attribute)
# Benefit: add additional logic when read, write or delete attributes
# Gives you getter, setter and deleter method


class Rectangle:

    def __init__(self, width, height):
        # self.width = width
        # self.height = height
        # for protected
        self._width = width
        self._height = height

    @property
    def height(self):
        return f"{self._height:.1f}cm"

    @property
    def width(self):
        return f"{self._width:.1f}cm"

    @width.setter
    def width(self, new_width):
        if new_width > 0:
            self._width = new_width
        else:
            print("width cannot be less than zero")

    @height.setter
    def height(self, new_height):
        if new_height > 0:
            self._height = new_height
        else:
            print("height cannot be less than zero")

    @width.deleter
    def width(self):
        del self._width
        print("width has been deleted")

    @height.deleter
    def height(self):
        del self._height
        print("height has been deleted")


rectangle = Rectangle(4, 5)


print(rectangle._width)
print(rectangle._height)

rectangle._height = 10
rectangle._width = 10

print(rectangle.width)
print(rectangle.height)

print(rectangle._width)
print(rectangle._height)


del rectangle.width
del rectangle.height

# after deletion
# print(rectangle._width)
# print(rectangle._height)
