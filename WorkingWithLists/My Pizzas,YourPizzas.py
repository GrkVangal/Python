pizzas =['pepperoni','margerita','hawaian']
friends_pizzas =pizzas[:]

pizzas.append('quattro formaggi')
friends_pizzas.append('veggie')

print("My favourite pizzas are:")
for pizza in pizzas:
    print(pizza)

print("\nMy friends favourite pizzas are:")
for pizza in friends_pizzas:
    print(pizza)
