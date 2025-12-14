class TS:
    def __init__(self, id, ten, diem, dt, kv):
        self.ma = f"TS{id:02d}"
        self.ten = ten
        self.diem = float(diem)
        self.dt = dt
        self.kv = kv
        self.ut = self.UT(dt, kv)
        self.td = self.diem + self.ut

        if self.td >= 20.5:
            self.kq = "Do"
        else:
            self.kq = "Truot"

    def UT(self, dt, kv):
        ut = 0
        if kv == "1":
            ut += 1.5
        elif kv == "2":
            ut += 1

        if dt != "Kinh":
            ut += 1.5
        return ut

    def out(self):
        print(self.ma, self.ten, self.td, self.kq)


t = int(input())
ds = []
for i in range(t):
    tmp = input().strip().split()
    ten = " ".join(x.capitalize() for x in tmp)
    diem = input().strip()
    dt = input().strip()
    kv = input().strip()
    ds.append(TS(i + 1, ten, diem, dt, kv))
ds.sort(key=lambda x: (-x.td, x.ma))
for i in ds:
    i.out()
