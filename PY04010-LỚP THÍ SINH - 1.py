class Thisinh:
    def __init__(self,name, birth, p1,p2,p3):
        self.name = name
        self.birth = birth
        self.p1 = p1
        self.p2 = p2
        self.p3 = p3
        self.total = p1+p2+p3
    def __str__(self):
        return f'{self.name} {self.birth} {self.total:.1f}'
    
name = input()
birth = input()
p1 = input()
p2 = input()
p3 = input()
a = Thisinh(name,birth,float(p1),float(p2),float(p3))
print(a)
