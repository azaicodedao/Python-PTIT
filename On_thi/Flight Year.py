import json, math

f = open("flights.json", "r")
reader = json.load(f)
rd = reader["flights"]
t = int(input())
for _ in range(t):
    s = input().split()
    n1 = str(s[0])
    s1 = str(s[1])
    ans = 0
    if s1 == "min":
        print(
            min(int(rd[i]["passengers"]) for i in range(len(rd)) if rd[i]["year"] == n1)
        )
    elif s1 == "max":
        print(
            max(int(rd[i]["passengers"]) for i in range(len(rd)) if rd[i]["year"] == n1)
        )
    elif s1 == "sum":
        print(
            sum(int(rd[i]["passengers"]) for i in range(len(rd)) if rd[i]["year"] == n1)
        )
    elif s1 == "avg":
        ans = sum(int(rd[i]["passengers"]) for i in range(len(rd))) / (len(rd))
        print(round(ans, 6))
