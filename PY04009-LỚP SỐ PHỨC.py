class Sophuc:
    def __init__(self,a,b):
      self.a = a
      self.b = b

    def Tinh_c(M,N):
       x = M.a+N.a
       y = M.b + N.b
       return Sophuc(x*M.a - y*M.b, y*M.a + x* M.b)

    def Tinh_D(M,N):
       x = M.a+N.a
       y = M.b + N.b
       return Sophuc(x*x -y*y, 2*x*y)
    
    def __str__(self):
       if self.b < 0:
          return f"{self.a} {self.b}i"
       else:
          return f'{self.a} + {self.b}i'
    
t = int(input())
for _ in range(t):
   a1,b1,a2,b2 = map(int,input().split())
   A = Sophuc(a1,b1)
   B = Sophuc(a2,b2)
   C = Sophuc.Tinh_c(A,B)
   D = Sophuc.Tinh_D(A,B)
   print(f'{C}, {D}')
   