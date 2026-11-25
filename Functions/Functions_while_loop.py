def get_formatted_name(first_name,last_name):
    #Return a full name neatly formated
    full_name = f"{first_name} {last_name}"
    return full_name.title()


#This is an infinite loop!
while True:
    print("\nPlease tell me your name:")
    f_name = (input("First_name: "))
    l_name = (input("Last name: "))

    formatted_name = get_formatted_name(f_name,l_name)
    print(f"\nHello, {formatted_name}!")
    