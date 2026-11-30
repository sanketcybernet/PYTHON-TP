countries_capital = {
    "india": "newdelhi",
    "burkinafaso": "ogadogue",
    "srilanka": "colombo",
    "australia": "Canberra"
}

def get_capital(countries, country="india"):
    capital = countries.get(country)

    if capital:
        print("Capital =", capital)
    else:
        print("Country not found!")

get_capital(countries_capital, "india")