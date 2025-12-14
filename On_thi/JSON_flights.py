import json

f = open("flights.json", "r")
# reader = json.load(f)
# rd = reader["flights"]
rd = eval(f.read())["flights"]  # Doc  = eval()
row = len(rd)
cols = len(rd[0]) if len(rd[0]) > 0 else 0
print(row, cols)
