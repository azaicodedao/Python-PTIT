import json


def country(s):
    ds_country = []
    cnt_country = 0
    cnt_cap = 0
    for x in s:
        if s[x].startswith(("A", "E", "I", "O", "U")):
            ds_country.append(x)
        if len(x) > 5:
            cnt_country += 1
        if len(s[x]) < 6:
            cnt_cap += 1
    return (ds_country, cnt_country, cnt_cap)


t = int(input())
for _ in range(t):
    s = json.loads(input())
    ans = "abc"
    print(country(s))
