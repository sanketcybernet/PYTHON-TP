a=input("enter a no: ")
b=input("enter a no: ")
c=input("enter a no: ")

if a >= b and a >= c:
    greatest = a
elif b >= a and b >= c:
    greatest = b
else:
    greatest = c

print("greatest no is:",greatest)
