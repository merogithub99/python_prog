class Car:
    def __init__(self, model, year, color, for_sale):
        self.model = model
        self.year = year
        self.color = color
        self.for_sale = for_sale

    # self is referring to the object we are currently working with
    def drive(self):
        print(f"you drive the car {self.model}")

    def stop(self):
        print(f"you stop the car {self.model}")

    def describe(self):
        print(f"{self.year}  {self.color}  {self.model}")
