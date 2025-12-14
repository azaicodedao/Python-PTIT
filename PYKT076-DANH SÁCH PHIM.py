from datetime import datetime


class PH:
    def __init__(self, id, kc, ten, st, tl):
        self.ma = f"P{id:03d}"
        self.kc = kc
        self.ten = ten
        self.st = int(st)
        self.tl = tl

    def out(self):
        print(self.ma, self.tl, self.kc, self.ten, self.st)


class TL:
    def __init__(self, id, tl):
        self.ma = f"TL{id:03d}"
        self.tl = tl


n, m = map(int, input().split())
ds1 = []
ds2 = []
for i in range(n):
    ds1.append(TL(i + 1, input().strip()))
for i in range(m):
    ma_tl = input().strip()
    tl = ""
    kc = input().strip()
    ten = input().strip()
    st = input().strip()
    for j in ds1:
        if ma_tl == j.ma:
            tl = j.tl
            break
    ds2.append(PH(i + 1, kc, ten, st, tl))
ds2.sort(key=lambda x: (datetime.strptime(x.kc, "%d/%m/%Y"), x.ten, -x.st))
for i in ds2:
    i.out()
