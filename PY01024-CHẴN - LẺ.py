from math import*
t = int(input())
def check (s):
    sum = 0
    for i in s:
        sum += int(i)
    if sum % 10 != 0: return False
    for i in range(0,len(s)-1):
        if abs(ord(s[i])-ord(s[i+1])) != 2: return False
    return True
while t :
    t-=1
    s = input()
    if check(s): print("YES")
    else: print("NO")
