from decimal import ROUND_HALF_UP, Decimal
class BangDiem:
    def __init__(self,id,name,point):
        self.id = f"HS{id:02d}"
        self.name = name
        x = 2*point[0]+2*point[1]
        for i in range(2, 10) :
            x += point[i]
        x /= 12
        self.total = x.quantize(Decimal("0.1"),ROUND_HALF_UP)
        if self.total >= 9: self.dgia = "XUAT SAC"
        elif self.total >= 8: self.dgia = "GIOI"
        elif self.total >= 7: self.dgia="KHA"
        elif self.total >= 5 : self.dgia="TB"
        else: self.dgia = "YEU"
    
    def out(self):
        print(f'{self.id} {self.name} {self.total} {self.dgia}')
    
t = int(input())
a=[]
for i in range(1,t+1):
    name = input()
    point = [Decimal(x) for x in input().split()]
    a.append(BangDiem(i,name,point))
a.sort(key=lambda x: (- x.total,x.id))
for x in a:
    x.out()