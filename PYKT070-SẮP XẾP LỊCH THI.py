from datetime import datetime


class Monthi:
    def __init__(self, ma, ten, ht):
        self.ma = ma
        self.ten = ten
        self.ht = ht


class Cathi:
    def __init__(self, id, ngay, gio, phong):
        self.id = f"C{id:03d}"
        self.ngay = ngay
        self.gio = gio
        self.phong = phong


class DSLichthi:
    def __init__(self, ca, mon, nhom, sosv):
        self.ca = ca
        self.mon = mon
        self.nhom = nhom
        self.sosv = sosv

    def out(self):
        print(
            self.ca.ngay, self.ca.gio, self.ca.phong, self.mon.ten, self.nhom, self.sosv
        )


f1 = open("MONTHI.in", "r")
f2 = open("CATHI.in", "r")
f3 = open("LICHTHI.in", "r")
t1 = int(f1.readline())
t2 = int(f2.readline())
t3 = int(f3.readline())
monthi = [
    Monthi(f1.readline().strip(), f1.readline().strip(), f1.readline().strip())
    for _ in range(t1)
]
cathi = [
    Cathi(i + 1, f2.readline().strip(), f2.readline().strip(), f2.readline().strip())
    for i in range(t2)
]
DSlichthi = []
for i in range(t3):
    idca, idmon, nhom, sosv = f3.readline().strip().split()
    mon, ca = "", ""
    for x in monthi:
        if idmon == x.ma:
            mon = x
            break
    for x in cathi:
        if idca == x.id:
            ca = x
            break
    DSlichthi.append(DSLichthi(ca, mon, nhom, sosv))

DSlichthi.sort(
    key=lambda x: (
        datetime.strptime(x.ca.ngay + " " + x.ca.gio, "%d/%m/%Y %H:%M"),
        x.ca.id,
    )
)
for x in DSlichthi:
    x.out()
