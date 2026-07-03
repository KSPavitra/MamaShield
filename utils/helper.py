import json

def load_hospitals():

    with open("data/hospitals.json", "r") as file:
        hospitals = json.load(file)

    return hospitals