from math import*
import sys
t = int(input())
while t:
    t-=1
    s = input()
    s1= ""
    m = 0
    for i in s:
        if i.isdigit(): s1+=i
        else: 
            if s1: 
                m = max(m,int(s1))
                s1=""        
    if len(s1) > 0: m = max(int(s1),m)
    print(m)
