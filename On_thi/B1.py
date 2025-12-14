import csv

f = open("students.csv", "r")
reader = csv.DictReader(f)
for row in reader:
    print(row)
