class sv:
    def __init__(self, ma, ten, sdt, email):
        self.ma = ma
        self.ten = ten
        self.sdt = sdt
        self.email = email


class detai:
    def __init__(self, ma, gv, detai):
        self.ma = f"DT{ma:03d}"
        self.gv = gv
        self.ten = ten


class BC:
    def __init__(self, hd, ma, ten, detai, gv):
        self.hd = int(hd)
        self.ma = ma
        self.ten = ten
        self.detai = detai
        self.gv = gv

    def out(self):
        print(self.ma, self.ten, self.detai, self.gv)


f1 = open("SINHVIEN.in", "r")
f2 = open("DETAI.in", "r")
f3 = open("HOIDONG.in", "r")
ds1, ds2 = [], []
t = int(f1.readline())
for _ in range(t):
    ma = f1.readline().strip()
    ten = f1.readline().strip()
    sdt = f1.readline().strip()
    email = f1.readline().strip()
    ds1.append(sv(ma, ten, sdt, email))

m = int(f2.readline())
for i in range(1, m + 1):
    gv = f2.readline().strip()
    ten = f2.readline().strip()
    ds2.append(detai(i, gv, ten))
bc = {}
k = int(f3.readline())
for i in range(1, k + 1):
    bc[i] = []
for _ in range(k):
    ma1, ma2, hd = f3.readline().strip().split()
    for x in ds1:
        if x.ma == ma1:
            for y in ds2:
                if y.ma == ma2:
                    bc[int(hd[-1])].append(BC(hd[-1], x.ma, x.ten, y.ten, y.gv))
                    break
            break

for i in range(1, k + 1):
    bc[i].sort(key=lambda x: x.ma)
for i in range(1, k + 1):
    print(
        f"DANH SACH HOI DONG {i}:",
    )
    for x in bc[i]:
        x.out()
