from math import*
t = int(input())
def check1(s):
    for i in s:
        if i !='0' and i != '2' and i!= '4' and i!= '6' and i!= '8': return False  

    return True
while t:
    t-=1
    n = input()
    for i in range (2,int(pow(10,len(n)//2))):
        val = int(str(i)+str(i)[::-1])
        if val < int(n) and check1(str(val)): print(val, end =" ")
    print()



