a = list()
max1 = 1e18+1
i = 1
while i <= max1:
    j = i
    while j <= max1:
        k = j
        while k <= max1:
            a.append(k)
            k*=5
        j*=3
    i*=2
a.sort()
def Binary(l,r,x):
    if l > r : return 'Not in sequence'
    mid = (l+r)//2
    if a[mid] == x: return mid+1
    if a[mid] < x: return Binary(mid+1,r,x)
    return Binary(l,mid-1,x)
t = int(input())
while t:
    t-=1
    n = int(input())
    print(Binary(0,len(a),n))