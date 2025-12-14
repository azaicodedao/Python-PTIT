from math import*
class Phanso:
    def __init__(self,t,m):
        self.t = t
        self.m = m
    def out(self):
        x = gcd(self.t,self.m)
        self.t//=x
        self.m//=x
        print(self.t,"/",self.m,sep="")
t,m = map(int,input().split())
a = Phanso(t,m)
a.out()