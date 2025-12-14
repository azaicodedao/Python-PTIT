import json

f = open("flights.json", "r")
reader = json.load(f)
rd = reader["flights"]
t = int(input())
for _ in range(t):
    s1, s2 = input().split()
    ans = sum(
        int(rd[i]["passengers"])
        for i in range(len(rd))
        if (s1 == rd[i]["year"] and s2 == rd[i]["month"])
    )
    if ans == 0:
        print("Invalid")
    else:
        print(ans)
