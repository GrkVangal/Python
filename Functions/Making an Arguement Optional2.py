def get_formated_name(first_name, last_name, middle_name=''):
    #return  full name neatly formatted.
    full_name=f"{first_name},{middle_name},{last_name}"
    return full_name.title()

musician = get_formated_name('john','lee','hooker')
musician = get_formated_name('john','hooker')
print(musician)