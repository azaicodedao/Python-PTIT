from math import*
t = int(input())
while t:
    t-=1
    a = input()
    b = a[::-1]
    c = gcd(int(a),int(b))
    if c == 1: print("YES")
    else: print("NO")