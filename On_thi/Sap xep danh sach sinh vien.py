class sv:
    def __init__(self, ma, ten, sdt, email):
        self.ma = ma
        self.fullname = ten
        self.sdt = sdt
        self.email = email
        res = ten.split()
        self.ten = res[-1]
        self.tendem = " ".join(res[1:-1])
        self.ho = res[0]

    def out(self):
        print(self.ma, self.fullname, self.sdt, self.email)


f = open("SINHVIEN.in", "r")
t = int(f.readline())
ds = []
for _ in range(t):
    ma = f.readline().strip()
    ten = f.readline().strip()
    sdt = f.readline().strip()
    email = f.readline().strip()
    ds.append(sv(ma, ten, sdt, email))
ds.sort(key=lambda x: (x.ten, x.ho, x.tendem, x.ma))
for x in ds:
    x.out()
