class Billing:
    def __init__(self):
        self.products = {}

    def Add_Product(self):
        name = input("Enter Product Name: ")
        quantity = int(input("Enter Quantity: "))
        price = int(input("Enter Price: "))

        self.products[name] = {
            "Quantity": quantity,
            "Price": price
        }

        print("Product Added Successfully!")

    def Display_Bill(self):
        total = 0

        print("\n----- Your Bill -----")

        for name, details in self.products.items():
            amount = details["Quantity"] * details["Price"]

            print("Product Name:", name)
            print("Quantity:", details["Quantity"])
            print("Price:", details["Price"])
            print("Amount:", amount)

            total = total + amount

        print("Grand Total:", total)


b1 = Billing()

while True:
    print("\n----- Billing System -----")
    print("1. Add Product")
    print("2. Display Bill")
    print("3. Exit")

    choice = int(input("Enter Your Choice: "))

    if choice == 1:
        b1.Add_Product()

    elif choice == 2:
        if len(b1.products) == 0:
            print("No Product Found!")
        else:
            b1.Display_Bill()

    elif choice == 3:
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")
