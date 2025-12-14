import math


class SV:
    def __init__(self, id, ten, d1, d2, d3):
        self.ma = f"SV{id:02d}"
        self.ten = ten
        self.tb = (
            math.ceil((float(d1) * 3 + float(d2) * 3 + float(d3) * 2) / 8 * 100) / 100
        )
        # self.tb = f"{tb:.2f}"

    def __str__(self):
        return self.ma + " " + self.ten + " " + f"{self.tb:.2f}"


t = int(input())
ds = []
for i in range(t):
    tmp = input().strip().split()
    ten = " ".join(x.capitalize() for x in tmp)
    d1 = input().strip()
    d2 = input().strip()
    d3 = input().strip()
    ds.append(SV(i + 1, ten, d1, d2, d3))
ds.sort(key=lambda x: (-x.tb, x.ma))
x = ds[0].tb
xh = 1
for i in range(t):
    if ds[i].tb < x:
        x = ds[i].tb
        xh = i + 1
    print(ds[i], xh)
