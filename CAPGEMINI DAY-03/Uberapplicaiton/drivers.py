import random
available_drivers=['Driver1:{"Name":"Mohith","age":25,"rating":4.5}', 'Driver2:{"Name":"Sathvik","age":25,"rating":4.5}', 'Driver3:{"Name":"Sai","age":25,"rating":4.5}', 'Driver4:{"name":"Sai","age":25,"rating":4.5}', 'Driver5:{"name":"Sai","age":25,"rating":4.5}']
def drivers():
    if available_drivers:
        assigned_driver=random.choice(available_drivers)
        return assigned_driver
    else:
        return "No drivers available"