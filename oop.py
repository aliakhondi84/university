class Vehicle:
    def __init__(self, make, model, year, color):
        self.make = make
        self.model = model
        self.year = year
        self.color = color
        self.speed = 0
        self.is_on = False

    def start(self):
        self.is_on = True
        print("Vehicle started.")

    def accelerate(self, amount):
        if self.is_on:
            if amount > 0:
                self.speed += amount
                print("Speed:", self.speed, "km/h")
            else:
                print("Invalid amount!")
        else:
            print("First start the vehicle!")

    def brake(self):
        self.speed = 0
        print("Vehicle stopped.")

    def show_info(self):
        return (
            f"Make: {self.make}\n"
            f"Model: {self.model}\n"
            f"Year: {self.year}\n"
            f"Color: {self.color}\n"
            f"Speed: {self.speed} km/h"
        )

    def move(self):
        print("Vehicle is moving.")


# Child Class 1: Electrical Car
class ElectricalCar(Vehicle):
    def __init__(self, make, model, year, color, battery_kwh):
        super().__init__(make, model, year, color)
        self.battery_kwh = battery_kwh
        self.charge_level = 100

    def charge(self, amount):
        if amount <= 0:
            print("Invalid charge amount!")
            return

        self.charge_level = min(100, self.charge_level + amount)
        print("Battery charge:", self.charge_level, "%")

    def move(self):
        print("Electric car is moving silently.")


# Child Class 2: Gasoline Car
class GasolineCar(Vehicle):
    def __init__(self, make, model, year, color, tank_capacity):
        super().__init__(make, model, year, color)
        self.tank_capacity = tank_capacity
        self.fuel_level = 0

    def refuel(self, amount):
        if amount <= 0:
            print("Invalid fuel amount!")
            return

        self.fuel_level = min(
            self.tank_capacity,
            self.fuel_level + amount
        )

        print("Fuel level:", self.fuel_level, "liters")


# Child Class 3: Truck
class Truck(Vehicle):
    def __init__(self, make, model, year, color, max_load):
        super().__init__(make, model, year, color)
        self.max_load = max_load
        self.current_load = 0

    def load(self, weight):
        if weight <= 0:
            print("Invalid weight!")
            return False

        if self.current_load + weight > self.max_load:
            print("Maximum load capacity exceeded!")
            return False

        self.current_load += weight
        print("Current load:", self.current_load, "kg")
        return True

    def unload(self):
        self.current_load = 0
        print("Truck unloaded.")

    def move(self):
        print("Truck is moving with heavy load.")


# Main Program

car1 = ElectricalCar("Tesla", "Model 3", 2024, "White", 75)

car2 = GasolineCar("Toyota", "Corolla", 2022, "Black", 50)

truck1 = Truck("Volvo", "FH", 2023, "Blue", 10000)


print("---------- ELECTRIC CAR ----------")
print(car1.show_info())
car1.start()
car1.accelerate(30)
car1.charge(20)
car1.move()


print("---------- GASOLINE CAR ----------")
print(car2.show_info())
car2.start()
car2.accelerate(40)
car2.refuel(30)
car2.move()


print("---------- TRUCK ----------")
print(truck1.show_info())
truck1.start()
truck1.load(5000)
truck1.load(3000)
truck1.unload()
truck1.move()