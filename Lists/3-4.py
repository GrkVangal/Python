motorcycles=['Honda','Yamaha','Suzuki']
print(motorcycles)

motorcycles[0] ='ducati'
print(motorcycles)

motorcycles.append('Honda')
print(motorcycles)

motorcycles.insert(0,'Vespa')
print(motorcycles)

del motorcycles[0]
print(motorcycles)

popped_motorcycle = motorcycles.pop()
print(motorcycles)
print(popped_motorcycle)
print(f"The last motorcicle i owned was a {popped_motorcycle.title()}.")

motorcycles.remove('Yamaha')
print(motorcycles)

