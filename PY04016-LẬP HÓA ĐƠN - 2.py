from datetime import datetime


class KH:
    def __init__(self, id, ten, phong, datein, dateout, dv):
        self.ma = f"KH{id:02d}"  # sua cho nay
        self.ten = ten
        self.phong = phong
        self.o = (
            datetime.strptime(dateout, "%d/%m/%Y")
            - datetime.strptime(datein, "%d/%m/%Y")
        ).days + 1
        self.dv = int(dv)
        self.tt = self.TT() + int(dv)

    def TT(self):
        if self.phong[0] == "1":
            return self.o * 25
        elif self.phong[0] == "2":
            return self.o * 34
        elif self.phong[0] == "3":
            return self.o * 50
        else:
            return self.o * 80

    def out(self):
        print(self.ma, self.ten, self.phong, self.o, self.tt)


t = int(input())
ds = []
for i in range(t):
    ten = input().strip()
    phong = input().strip()
    datein = input().strip()
    dateout = input().strip()
    dv = input().strip()
    ds.append(KH(i + 1, ten, phong, datein, dateout, dv))
ds.sort(key=lambda x: (-x.tt))
for x in ds:
    x.out()
