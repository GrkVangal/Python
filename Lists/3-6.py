names=['Mike','Charles','George']

guest1=names[0]
guest2=names[1]
guest3=names[2]

print(f"\nHi {guest1.title()} you are invited to dinner!.")
print(f"\nHi {guest2.title()} you are invited to dinner!.")
print(f"\nHi {guest3.title()} you are invited to dinner!.")

print(f"\nOh no! {guest1.title()} cannot make it to the party!")

del names[0]
names.append('Steve')

guest1=names[0]
guest2=names[1]
guest3=names[2]

print(f"\nHi {guest1.title()} you are invited to dinner!.")
print(f"\nHi {guest2.title()} you are invited to dinner!.")
print(f"\nHi {guest3.title()} you are invited to dinner!.")

print("\nHey I ordered a larger dinner table i will invite 3 more guests!")

names.insert(0,'John')
names.insert(1,'Katherine')
names.append('Konstantine')

guest1=names[0]
guest2=names[1]
guest3=names[2]
guest4=names[3]
guest5=names[4]
guest6=names[5]

print(f"Now i have invited {guest1.title()}")
print(f"Now i have invited {guest2.title()}")
print(f"Now i have invited {guest3.title()}")
print(f"Now i have invited {guest4.title()}")
print(f"Now i have invited {guest5.title()}")
print(f"Now i have invited {guest6.title()}")

print("\nWell damm it looks like my new table will not arrive on time and as a result i can only host 2 guests.")
no_invite1='Steve'
no_invite2='John'
no_invite3='Katherine'
no_invite4='Konstantine'

names.remove(no_invite1)
names.remove(no_invite2)
names.remove(no_invite3)
names.remove(no_invite4)

guest1=names[0]
guest2=names[1]


print(f"\n{guest1.title()} is still invited")
print(f"{guest2.title()} is still invited")
print(f"I'm inviting {len(names)} people to dinner")


del names[0]
del names[-1]
print(names)
