# static methods = a method that belongs to a class rather than any object from that class (instance) usually used for general utility functions

# instance methods = best for operations on instances of the class (objects)

# static methods = best for utility functions that do not need access to class data


class Employee:

    def __init__(self, name, position):
        self.name = name
        self.position = position

    # instance method
    def get_info(self):
        return f"{self.name} = {self.position}"

    @staticmethod
    def is_valid_position(position):
        valid_position = ["cook", "cashier", "manager"]
        return position in valid_position


emp1 = Employee("ram", "cook")
emp2 = Employee("hari", "manager")
emp3 = Employee("gita", "cashier")


print(emp1.get_info())
print(emp2.get_info())
print(emp3.get_info())
print(f"Is it valid ={Employee.is_valid_position("cook")}")
