class Monthi:
    def __init__(self, ma, ten, hinhthuc):
        self.ma = ma
        self.ten = ten
        self.hinhthuc = hinhthuc

    def out(self):
        print(self.ma, self.ten, self.hinhthuc)


t = int(input())
a = []
for _ in range(t):
    ma = input()
    ten = input()
    ht = input()
    a.append(Monthi(ma, ten, ht))
a.sort(key=lambda x: (x.ma))
for x in a:
    x.out()
