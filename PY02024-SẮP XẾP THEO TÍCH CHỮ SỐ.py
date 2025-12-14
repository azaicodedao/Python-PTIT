t = int(input())
def Mul(n):
    m = 1
    for i in n :
        m*= int(i)
    return m
while t:
   t-=1
   n = int(input())
   a = list(map(int,input().split()))
   a.sort(key=(lambda x : (Mul(str(x)),x)) )
   print(*a)