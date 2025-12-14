import json

f = open("inventory.json", "r")
ds = {}
# tmp = f.read()
# rd1 = eval(tmp)["products"]
# rd2 = eval(tmp)["sales"]
tmp = json.load(f)
rd1 = tmp["products"]
rd2 = tmp["sales"]
for x in rd1:
    ds.update({x["id"]: [x["name"], int(x["stock"])]})
for x in rd2:
    ds[x["product_id"]][1] -= int(x["quantity"])
for p in ds:
    print(ds[p][0], ds[p][1])
