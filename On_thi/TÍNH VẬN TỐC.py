from datetime import datetime


class CR:
    def __init__(self, ten, dc, td):
        self.ten = ten
        self.dc = dc
        res = "".join(x[0].upper() for x in dc.split())
        res += "".join(x[0].upper() for x in ten.split())
        self.ma = res
        self.tg = (
            datetime.strptime(td, "%H:%M") - datetime.strptime("6:00", "%H:%M")
        ).seconds / 60

        self.vt = 120 / (self.tg / 60)

    def out(self):
        print(self.ma, self.ten, self.dc, round(self.vt), "Km/h")


t = int(input())
ds = []
for _ in range(t):
    ten = input()
    dc = input()
    td = input()
    ds.append(CR(ten, dc, td))
ds.sort(key=lambda x: -x.vt)
for i in ds:
    i.out()
