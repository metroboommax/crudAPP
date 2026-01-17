#polymorphism
class Car:
    def __init__(self, name, brand):
        self.name = name
        self.brand = brand

    def travel(self):
        print(self.name + " travel by land")
class Boat:
    def __init__(self, name, brand):
        self.name = name
        self.brand = brand

    def travel(self):
        print(self.name + " travel by water")
class Plane:
    def __init__(self, name, brand):
        self.name = name
        self.brand = brand

    def travel(self):
        print(self.name + " travel by air")
c = Car("Corolla", "Toyota")
b = Boat("Yacht","XYZ")
p = Plane("Boeing 747", "Boeing")
for x in (c, b, p):
    x.travel()
