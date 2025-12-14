t = int(input())
for x in range(t):
    n = int(input())
    a = list(map(int,input().split()))
    b = list(map(int,input().split()))
    a = sorted(a)
    b = sorted(b)
    
    ok = 1
    for i in range (n) :
      if(a[i] > b[i]):
         print('NO')
         ok = 0
         break
    if ok :print('YES')