from math import *
t = int(input())

def check(s,s2):
    for i in range (1,len(s)):
        if abs(ord(s[i]) - ord(s[i-1])) != abs(ord(s2[i]) - ord(s2[i-1])): #/ ord: chuyen ki tu thanh so trong ASCII
            return False
    return True
while t:
    t-=1
    s = input();
    s2 = s[::-1] #/ Dao nguoc
    if check(s,s2):
        print("YES")
    else:
        print("NO")
