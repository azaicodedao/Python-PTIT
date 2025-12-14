from datetime import datetime


class NV:
    def __init__(self, ma, ten, vao, ra):
        self.ma = ma
        self.ten = ten
        self.lam = (
            (datetime.strptime(ra, "%H:%M") - datetime.strptime(vao, "%H:%M")).seconds
        ) // 60 - 60
        if self.lam / 60 >= 8:
            self.tt = "DU"
        else:
            self.tt = "THIEU"
        self.h = self.lam // 60
        self.m = self.lam % 60

    def out(self):
        print(self.ma, self.ten, f"{self.h} gio {self.m} phut", self.tt)


t = int(input())
ds = []
for _ in range(t):
    ma = input()
    ten = input()
    vao = input().strip()
    ra = input().strip()
    ds.append(NV(ma, ten, vao, ra))
ds.sort(key=lambda x: -x.lam)
for x in ds:
    x.out()
