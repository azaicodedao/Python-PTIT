class NV:
    def __init__(self, id, name, lt, th):
        self.id = "TS0" + str(id)
        self.name = name
        self.th = th
        if lt > 10:
            lt /= 10
        if th > 10:
            th /= 10
        self.tb = (lt + th) / 2

        if self.tb < 5:
            self.xl = "TRUOT"
        elif self.tb < 8:
            self.xl = "CAN NHAC"
        elif self.tb < 9.5:
            self.xl = "DAT"
        else:
            self.xl = "XUAT SAC"

    def out(self):
        print(self.id, self.name, f"{self.tb:.2f}", self.xl)


a = []
n = int(input())
for i in range(n):
    id = i + 1
    name = input()
    lt = float(input())
    th = float(input())
    a.append(NV(id, name, lt, th))
a = sorted(a, key=lambda x: -x.tb)
for x in a:
    x.out()

    # id : f'TS{id:02d}' sai !!
