import csv

with open("users.csv", "r") as file:

    reader = csv.reader(file)

    for row in reader:
        print("Name :", row[0])
        print("Email:", row[1])
        print("Age  :", row[2])
        print("----------------")