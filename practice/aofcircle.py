def area_of_circle(radius, pi = 3.14):
    area = pi * radius * radius
    print("Area of circle:", area)

radius =int(input("enter radius of circle: "))

aoc=area_of_circle(radius)

print("Area of circle is : ",aoc)