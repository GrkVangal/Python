from privileges import Admin

admin_1 = Admin('Adam','Admin','NYC',28,['can add post','can delete post','can ban user'])
admin_1.privileges.show_privileges()
