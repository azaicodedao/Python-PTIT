from datetime import datetime


class sv:
    def __init__(self, ten, vao, ra):
        self.ten = ten
        self.onl = (
            int(
                (
                    datetime.strptime(ra, "%d/%m/%Y %H:%M:%S")
                    - datetime.strptime(vao, "%d/%m/%Y %H:%M:%S")
                ).seconds
            )
            // 60
        )

    def out(self):
        print(self.ten, self.onl)


f = open("ONLINE.in", "r")
ds = []
t = int(f.readline())
for i in range(t):
    ten = f.readline().strip()
    vao = f.readline().strip()
    ra = f.readline().strip()
    ds.append(sv(ten, vao, ra))
ds.sort(key=lambda x: -x.onl)
for x in ds:
    x.out()
