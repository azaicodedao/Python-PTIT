from math import*
t = int(input())
while t:
    t-=1
    s = input()
    s1 = 0
    for i in s:
        s1 += factorial(int(i))
    if s == str(s1): print("Yes")
    else: print("No")
    