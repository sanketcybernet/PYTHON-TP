import csv
with open("C:\\Users\\Admin\\Documents\\PYTHON TP\\departments.csv", newline='') as file:
    data = csv.reader(file)

    for row in data:
        print(row)
