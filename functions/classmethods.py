# class meth = allow operations related to the class itself
# take(cls) as the first parameter, which represents the class itsef





# Instance method — needs self — works on instance state.

# Class method (@classmethod) — needs cls — works on class state / alt constructors.

# Static method (@staticmethod) — no self/cls — utility function in class namespace.

# Property (@property) — attribute-style access to method.

# Magic methods — special behavior/protocols (operators, len(), iteration).

# Abstract method — declares required behavior for subclasses.

class Student:
    count = 0
    total_gpa = 0

    def __init__(self, name, gpa):
        self.name = name
        self.gpa = gpa
        Student.count += 1
        Student.total_gpa += gpa

    def get_info(self):
        return f"{self.name} {self.gpa}"

    @classmethod
    def get_count(cls):
        return f"Total number of student is {cls.count} They are: "

    @classmethod
    def get_avg_gpa(cls):
        if cls.count == 0:
            return 0
        else:
            return f"{cls.total_gpa / cls.count:.2f}"


Student1 = Student("ram", 3.2)
Student2 = Student("hari", 3.0)
Student3 = Student("gita", 3.9)

print(Student.get_count())
print(Student1.get_info())
print(Student2.get_info())
print(Student3.get_info())


print( f"The average gpa is :{Student.get_avg_gpa()}")
