# Đọc file flights.csv và in ra số dòng, số cột của file
import csv

f = open("flights.csv", "r")
reader = csv.reader(f)
row = list(reader)
cols = len(row[0]) if row > 0 else 0
print(len(row), cols)
