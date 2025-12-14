from math import*
t = int(input())
def check(s):
    for i in s:
        if i !='0' and i != '2' and i!='4' and i!='6' and i!='8': return False
    return True
while t:
    t-=1
    n = int(input())
    s = str(n)
    for i in range (1,int(pow(10,len(s)//2))):
        if int(str(i)+str(i)[::-1]) < n and check(str(i)) :
            print(str(i)+str(i)[::-1],end = " ")
    print()