# class vars=shared among all instances fo a class
# it is defines outside of the cons unlike instance variables 
# allow you to share data among all objects created from that class
# instance varibales is defined inside of the cons

# class Car:
#   # class var
#   wheels = 4

#   def __init__(self,model,year):
#     # instance var
#     self.model=model
#     self.year=year



class Student:

  class_year=2024
  num_of_std=0

  def __init__(self,name,age):
    self.name=name
    self.age=age
    Student.num_of_std+=1
    # it will incremented by the no of instance we make of the class below is 2 std1 and std2

std1=Student("Ram",20)
std2=Student("Hari",22)
std3=Student("Geeta",22)


print(std1.name  , std1.age, std1.class_year)
print(std2.name , std2.age,Student.class_year)
print(std3.name , std3.age,Student.class_year)

print(Student.num_of_std)

# it is good practise to access the class varible with the name of the class not with object like above