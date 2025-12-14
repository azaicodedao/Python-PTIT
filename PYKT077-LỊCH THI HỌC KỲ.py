from datetime import datetime


class LT:
    def __init__(self, ma, ma_mon, ten, ngay, gio, nhom):
        self.ma_thi = f"T{ma:03d}"
        self.ma = ma_mon
        self.ten = ten
        self.ngay = ngay
        self.gio = gio
        self.nhom = nhom

    def out(self):
        print(self.ma_thi, self.ma, self.ten, self.ngay, self.gio, self.nhom)


class MH:
    def __init__(self, ma, ten):
        self.ma = ma
        self.ten = ten


ds1 = []
ds2 = []
n, m = map(int, input().split())
for i in range(n):
    ma = input().strip()
    ten = input().strip()
    ds1.append(MH(ma, ten))
for i in range(m):
    s = input().split()
    for x in ds1:
        if x.ma == s[0]:
            ds2.append(LT(i + 1, x.ma, x.ten, s[1], s[2], s[3]))
            break
ds2.sort(
    key=lambda x: (
        datetime.strptime(x.ngay, "%d/%m/%Y"),
        datetime.strptime(x.gio, "%H:%M"),
        x.ma,
    )
)
for i in ds2:
    i.out()
