from math import*
import sys
t = int(input())
while t:
    t-=1
    s = input()
    s1= ""
    m = sys.maxsize
    for i in s:
        if i.isdigit(): s1+=i
        else: 
            if s1: 
                m = min(m,int(s1))
                s1=""        
    if len(s1) > 0: m = min(int(s1),m)
    print(m)
