abc = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
def convert(n,b):
    s = ""
    while n > 0:
        s+= abc[n%b]
        n//=b
    return s[::-1]
t = int(input())
while t :
    t-=1
    n,b = map(int,input().split())
    print(convert(n,b))