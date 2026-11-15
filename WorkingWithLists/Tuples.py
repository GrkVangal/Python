dimensions=(200, 50)
print(dimensions[0])
print(dimensions[1])

#If you try to cahnge an item in a tuple

#dimensions[0]=250

#It will return an Error Message because we are trying to alter a tuple which can't be done to that type of object.

print("Tuple Loop")
dimensions=(200, 50)
for dimension in dimensions:
    print(dimension)