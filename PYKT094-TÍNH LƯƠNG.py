class NV:
    def __init__(self, ma, ten, ban, lcb, cong):
        self.ma = ma
        self.ten = ten
        self.ban = ban
        self.lcb = int(lcb)
        self.cong = int(cong)
        self.hs = self.HS(ma)
        self.lg = self.lcb * self.cong * self.hs * 1000

    def HS(self, ma):
        n = ma[0]
        y = int(ma[1:3])
        if n == "A":
            if 1 <= y <= 3:
                return 10
            elif 4 <= y <= 8:
                return 12
            elif 9 <= y <= 15:
                return 14
            else:
                return 20
        elif n == "B":
            if 1 <= y <= 3:
                return 10
            elif 4 <= y <= 8:
                return 11
            elif 9 <= y <= 15:
                return 13
            else:
                return 26
        elif n == "C":
            if 1 <= y <= 3:
                return 9
            elif 4 <= y <= 8:
                return 10
            elif 9 <= y <= 15:
                return 12
            else:
                return 14
        else:
            if 1 <= y <= 3:
                return 8
            elif 4 <= y <= 8:
                return 9
            elif 9 <= y <= 15:
                return 11
            else:
                return 13

    def out(self):
        print(self.ma, self.ten, self.ban, self.lg)


class B:
    def __init__(self, ma, ten):
        self.ma = ma
        self.ten = ten


n = int(input())
ds1 = []
for i in range(n):
    s = input()
    ma = s[0:2]
    ten = s[3:]
    ds1.append(B(ma, ten))
ds2 = []
m = int(input())
for i in range(m):
    ma = input().strip()
    ten = input()
    lcb = input()
    cong = input()
    key = ma[-2:]
    for i in ds1:
        if key == i.ma:
            ds2.append(NV(ma, ten, i.ten, lcb, cong))
for x in ds2:
    x.out()
