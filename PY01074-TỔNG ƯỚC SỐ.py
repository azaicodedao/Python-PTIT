from math import*
t = int(input())
a = [0]*2000001
def isPrime():
    a[0] = a[1] =0
    for i in range (2,int(sqrt(2000001))+1):
        if a[i]==0:
            a[i] = i
            for j in range(i*i,2000001,i):
                if a[j] == 0:
                    a[j] = i
    for i in range (int(sqrt(2000000)),2000001):
        if a[i] == 0:
            a[i] = i
isPrime()
ans = 0
while t:
    t-=1
    n = int(input())
    while(n > 1):
        ans+=a[n]
        n//=a[n]
print(ans)
