numbers =list(range(1,5))
print(numbers)

print("===========")

even_numbers = list(range(2,11,2))
print(even_numbers)

print("===========")

squares =[]
for value in range(1,11):
    square=value ** 2
    squares.append(square)
    print(squares)
print("===========")
    #Or 
squares=[]
for value in range(1,11):
    squares.append(value**2)
print(squares)

