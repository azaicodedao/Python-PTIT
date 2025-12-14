class MH:
    def __init__(self, ma, ten, sl, dg, ck):
        self.ma = ma
        self.ten = ten
        self.sl = sl
        self.dg = dg
        self.ck = ck
        self.tt = dg * sl - ck

    def out(self):
        print(self.ma, self.ten, self.sl, self.dg, self.ck, self.tt)


ds = []
t = int(input())
for _ in range(t):
    ma = input().strip()
    ten = input().strip()
    sl = int(input().strip())
    dg = int(input().strip())
    ck = int(input().strip())
    ds.append(MH(ma, ten, sl, dg, ck))
ds.sort(key=lambda x: -x.tt)
for i in ds:
    i.out()
