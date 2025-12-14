import json


def getsize(s):
    return int(s.split()[0])


ds = {}


def solve(rd):
    total = 0
    for x in rd:
        if isinstance(rd[x], dict):
            total += solve(rd[x])
        else:
            total += getsize(rd[x])
    return total


# Kich thuc thu muc theo muc
def dfs(x, level):
    if level not in ds:
        ds[level] = 0
    for it in x:
        if isinstance(x[it], dict):
            dfs(x[it], level + 1)
        else:
            ds[level] += getsize(x[it])


f = open("Json_folder.json", "r")
read = json.load(f)
print(solve(read))
dfs(read, 0)
for lv in ds:
    print(f"Level {lv}: {ds[lv]} KB")
