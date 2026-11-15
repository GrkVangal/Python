foods =('rice','chicken','salad','soup','bread')

print("Original menu:")
for food in foods:
    print(food)

#Try and modify an item Witch Python will reject
try:
    foods[0]='pasta'
except TypeError as error:
    print(f"\nCan't modify a tuple:{error}")

#The restaurant changes 2 items
foods =('rice','steak','salad','pasta','bread',)

print("\nREVISED MENU:")
for food in foods:
    print(food)