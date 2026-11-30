farenheit=int(input("enter temp in farenheit: "))

def fahrenheit_to_celsius(f):
    c = (f - 32) * 5 / 9
    return c

temp_f = 98.6
temp_c = fahrenheit_to_celsius(temp_f)

print(f"{temp_f}°F is equal to {temp_c:.2f}°C")

