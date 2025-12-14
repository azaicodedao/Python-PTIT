digit = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
def convert(n,b):
    s=""
    while n:
        s+=str(digit[n%b])
        n//=b
    print(s[::-1])
t = int(input())
while t:
    t-=1
    n,b = map(int,input().split())
    convert(n,b)