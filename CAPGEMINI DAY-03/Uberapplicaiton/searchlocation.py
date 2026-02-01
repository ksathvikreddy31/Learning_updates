from drivers import drivers
import random

available_locations=["Hyderabad","Bangalore","Chennai","Mumbai","Delhi"]

def searchlocations(location):
    if location in available_locations:
        print("Location is available")
        return {location}
    else:
        print("Location not found")
        return "Location not found"


def calculate_distance(source, destination):
    distance = random.randint(5, 50)
    return distance
