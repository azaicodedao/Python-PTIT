class GV:
    def __init__(self, id, ten, ma, tin, cm):
        self.id = f"GV{id:02d}"
        self.ten = ten
        self.tin = float(tin)
        self.cm = float(cm)
        self.sub = self.SUB(ma)
        self.ut = self.UT(ma)
        self.td = self.tin * 2 + self.cm + self.ut

        if self.td >= 18:
            self.kq = "TRUNG TUYEN"
        else:
            self.kq = "LOAI"

    def SUB(self, ma):
        if ma[0] == "A":
            return "TOAN"
        elif ma[0] == "B":
            return "LY"
        return "HOA"

    def UT(self, ma):
        if ma[1] == "1":
            return 2.0
        elif ma[1] == "2":
            return 1.5
        elif ma[1] == "3":
            return 1.0
        return 0.0

    def out(self):
        print(self.id, self.ten, self.sub, self.td, self.kq)


t = int(input())
ds = []
for i in range(t):
    ten = input().strip()
    ma = input().strip()
    tin = input().strip()
    cm = input().strip()
    ds.append(GV(i + 1, ten, ma, tin, cm))
ds.sort(key=lambda x: -x.td)
for i in ds:
    i.out()
