import math
class Point:
    def __init__(self,x,y):
        self.x = x
        self.y = y
    def distance(self,p2):
        return math.sqrt(pow(p2.x-self.x,2)+pow(p2.y-self.y,2))
class Triangle:
    def __init__(self,a,b,c):
        self.a = a
        self.b = b
        self.c = c
    def area(self):
        x1 = self.a.distance(self.b)
        x2 = self.b.distance(self.c)
        x3 = self.a.distance(self.c)
        
        if x1 + x2 <= x3 or x1 +x3 <= x2 or x2 + x3 <= x1:
            print("INVALID")
        else:
            p = math.sqrt((x1+x2+x3)*(x1+x2-x3)*(-x1+x2+x3)*(x1+x3-x2)) *0.25
            # -x1+x2+x3 moi AC
            print('{:.2f}'.format(p))
a = []
t = int(input())
# Nhap vao phai nhap the nay
for x in range(t):
    a += [float(i) for i in input().split()]
i = 0
for index in range(t):
    triangle = Triangle(Point(a[i], a[i+1]), Point(a[i+2], a[i+3]), Point(a[i+4], a[i+5]))
    triangle.area()
    i += 6