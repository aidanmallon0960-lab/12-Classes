from car import Car

# create instance of a class (an object)
car1 = Car("Short Bus", 2024, "yellow", True) # object created
car2 = Car("Battle Bus", 1, "blue", True)
car3 = Car("Little Tykes", 2020, "red", True)

# each car has its own attributes. We can access them with dot notation
print(car2.model)
print(f"{car3.model} {car3.year} {car3.color} {car3.for_sale}")

car1.drive()
car3.drive()