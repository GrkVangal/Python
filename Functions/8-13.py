def build_profile(first,last,**user_info):
    #Build a Dictionary containing everything we know about a user.
    user_info['first_name'] = first
    user_info['last_name'] = last
    return user_info

user_info = build_profile('Thanasis','Bimpikas',location='Piraeus',language='python',mood='great')
print(user_info)