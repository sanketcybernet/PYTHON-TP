import json

food_rating = {"organic dog food": 2, "human food": 10}

with open("food.json", "w") as file:
    json.dump(food_rating, file)

print(food_rating)

person = {
    "name": "Sanket",
    "isTall": True,
    "hobbies": ["eating", "sleeping", "traveling"],
    "age": 21,
    "address": {
        "work": None,
        "home": ["India", "Mumbai"]
    },
    "friends": [
        {
            "name": "Mayur",
            "hobbies": ["eating", "sleeping", "reading"]
        },
        {
            "name": "Aryan",
            "hobbies": ["eating", "sleeping", "reading"]
        }
    ]
}

with open("hello_person.json", "w", encoding="utf-8") as write_file:
    json.dump(person, write_file)