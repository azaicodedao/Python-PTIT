from datetime import datetime


def TG(tg):
    h, m = map(int, tg.split(":"))
    return h * 60 + m


class CR:
    def __init__(self, ten, dv, td):
        self.ten = ten
        self.dv = dv
        c = td.split(":")
        # self.tt = 120 / (int(c[0]) - 6 + int(c[1]) / 60)
        self.tg = TG(td) - TG("6:00")
        self.tt = 120 / (self.tg / 60)
        self.ma = self.MA()

    def MA(self):
        ma = ""
        for x in list(self.dv.split()):
            ma += x[0].upper()
        for x in list(self.ten.split()):
            ma += x[0].upper()
        return ma

    def out(self):
        print(self.ma, self.ten, self.dv, round(self.tt), "Km/h")


t = int(input())
ds = []
for _ in range(t):
    ten = input().strip()
    dv = input().strip()
    td = input().strip()
    ds.append(CR(ten, dv, td))
ds.sort(key=lambda x: -x.tt)
for x in ds:
    x.out()
