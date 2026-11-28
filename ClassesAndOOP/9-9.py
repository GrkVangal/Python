class Car:
    #A simple attempt to represent a car.
    def __init__(self,make,model,year):
        #Initialize attributes to describe a car.
        self.make =  make
        self.model = model
        self.year = year
        self.odometer_reading = 0

    def get_descriptive_name(self):
        #Return a neatly formatted descriptive name.
        long_name =f"{self.year} {self.make} {self.model}"
        return long_name.title()

    def read_odometer(self):
        #Print a Statement showing the car's mileage.
        print(f"This car has {self.odometer_reading} miles on it.")

    def update_odometer(self,mileage):
        #Set the odometer value to the given value.
        #Reject the change if it tries to roll odometer back.
        if mileage >= self.odometer_reading:
            self.odometer_reading = mileage
        else:
            print("You cannot roll back an odometer!")

    def increment_odometer(self,miles):
        self.odometer_reading += miles

    def fill_gas_tank(self):
        print("Gas tank is filled")



class Battery:
    #A simple attempt to model a battery for an electric car.

    def __init__(self,battery_size=75):
        #Initialize the batterys attributes.
        self.battery_size = battery_size

    def describe_battery(self):
        #Print a statement describing a battery size.
        print(f"This car has a {self.battery_size}-kWh battery.")
    
    def get_range(self):
        #Print a statement describing the range of the battery.
        if self.battery_size == 75:
            range = 260
        elif self.battery_size == 150:
            range = 315

        print(f"This car can go about {range} miles on a full charge")

    def upgrade_battery(self):
        #Check battery and set capacity to 100.
        if self.battery_size != 100:
            self.battery_size =150


class ElectricCar(Car):
    #Initialize attributes of the parent class
    #Then initialize attributes specific to an electric car.

    def __init__(self, make, model, year):
        #Initialize attribures of the parent class.
        super().__init__(make, model, year)
        self.battery = Battery()

    #def describe_battery(self):
        #Print a statement describing the battery size.
   #     print(f"This car has a {self.battery_size} kWh battery.")

   # def fill_gas_tank(self):
   #         print("This car does not have a gas tank!")


my_leaf =ElectricCar('Nissan','leaf',2024)
my_leaf.battery.get_range()
my_leaf.battery.upgrade_battery()
my_leaf.battery.get_range()