t = int(input())
def check(a):
    if len(a) != 4 : return False
    for x in a:
        if not x.isdigit() : return False
        if int(x) < 0 or int(x) > 255: return False
    return True
while t:
    t-=1
    a =input().split(".") # khong ep kieu luon vi co the co ki tu ''
    if check(a) : print("YES")
    else: print("NO")