class SV:
    def __init__(self, ma, ten, lop):
        self.ma = ma
        self.ten = ten
        self.lop = lop
        self.cc = 0
        self.note = ""

    def out(self):
        print(self.ma, self.ten, self.lop, self.cc, self.note)


# class DD:
#     def __init__(self, ma, dd):
#         self.ma = ma
#         self.dd = dd
#         self.cc = 10
#         for x in dd:
#             if x == "m":
#                 self.cc -= 1
#             elif x == "v":
#                 self.cc -= 2
#         self.cc = max(self.cc, 0)


n = int(input())
ds = []
for _ in range(n):
    ma = input()
    ten = input()
    lop = input()
    ds.append(SV(ma, ten, lop))
for _ in range(n):
    ma, dd = map(str, input().split())
    cc = 10
    for x in dd:
        if x == "m":
            cc -= 1
        elif x == "v":
            cc -= 2
    cc = max(cc, 0)
    for x in ds:
        if ma == x.ma:
            x.cc = cc
            if cc == 0:
                x.note = "KDDK"
for x in ds:
    x.out()
