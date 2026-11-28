
class Restaurant:
    # A simple restaurant class

    def __init__(self, restaurant_name, cuisine_type):
        # Initialize restaurant name and cuisine type
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = 0

    def describe_restaurant(self):
        # Describes a restaurant
        print(f"The restaurant is called {self.restaurant_name}.")
        print(f"The cuisine type is {self.cuisine_type}.")

    def open_restaurant(self):
        # Describes that the restaurant is open
        print(f"The restaurant {self.restaurant_name} is open.")

    def set_number_served(self, guests):
        # Set the number of served customers
        self.number_served = guests

    def increment_number_served(self, increment):
        # Add customers to the number already served
        self.number_served += increment


restaurant = Restaurant('Varoulko', 'Greek')

print(f"Number served: {restaurant.number_served}")

restaurant.number_served = 200
print(f"Number served: {restaurant.number_served}")

restaurant.set_number_served(300)
print(f"Number served: {restaurant.number_served}")

restaurant.increment_number_served(100)
print(f"Number served: {restaurant.number_served}")
