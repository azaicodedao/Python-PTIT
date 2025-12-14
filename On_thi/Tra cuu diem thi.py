import json

f = open("Student.json", "r")
rd = json.load(f)
ds = {}
for x in rd:
    print(x["name"], x["age"])
