from math import*
class Phanso:
    def __init__(self,t,m):
        self.t = t
        self.m = m
    def add(self, b):
        self.t = self.t * b.m + b.t*self.m
        self.m*=b.m
    def out(self):
        x = gcd(self.t,self.m)
        self.t//=x
        self.m//=x
        print(self.t,"/",self.m,sep="")
t1,m1,t2,m2 = map(int,input().split())
a = Phanso(t1,m1)
b = Phanso(t2,m2)
a.add(b)
a.out()