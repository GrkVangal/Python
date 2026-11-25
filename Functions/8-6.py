def city_country(city,country):
    #Return formated citycountry name.
    return f"{city.title()},{country.title()}"

print(city_country("New York","united States"))
print(city_country("london","united Kindom"))
print(city_country('berlin','gErmany'))