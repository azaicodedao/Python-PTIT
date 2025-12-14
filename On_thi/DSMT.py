t = int(input())
MT = {}
for _ in range(t):
    MT.update({input(): [input(), input()]})
a = sorted(MT, key=lambda x: x)
for x in a:
    print(x, MT[x][0], MT[x][1])
