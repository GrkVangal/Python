def make_pizza(*toppings):
    #Summarize the pizza we are about to make.
    for topping in toppings:
        print(f"-{topping}")

make_pizza('Pepperoni')
make_pizza('mushrooms','green peppers','extra cheese')