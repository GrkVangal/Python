class Restaurant:
    #A simple restaurant class


    def __init__(self,restaurant_name,ciusine_type):
        #Initialize restaurant name and cuisine type arguements
        self.restaurant_name = restaurant_name
        self.cuisine_type = ciusine_type

    def describe_resaurant(self):
        #Describes a restaurant
        print(f"The restaurant is called {self.restaurant_name}.")
        print(f"The cuisine type is {self.cuisine_type}")
    def open_restaurant(self):
        #Describes that restaurant is open
        print(f"The restaurant {self.restaurant_name} is open.")

restaurant = Restaurant('Varoulko','Greek')
print(f"Restaurant name: {restaurant.restaurant_name}.")
print(f"Restaurant cuisine: {restaurant.cuisine_type}.")
restaurant.describe_resaurant()
restaurant.open_restaurant()
