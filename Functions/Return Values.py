def get_formatted_name(first_naame,last_name):
    #Return a full name, neatly formted.
    full_name=f"{first_naame} {last_name}"
    return full_name.title()

musician =get_formatted_name('Bill','Clinton')
print(musician)