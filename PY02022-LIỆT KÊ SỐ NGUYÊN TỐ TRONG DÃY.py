from math import*
def isPrime(n):
    if n < 2 : return False
    if n == 2 : return True
    if n % 2== 0: return False  
    for i in range(3,int(sqrt(n))+1,2):
        if n % i == 0: return False
    return True
n = int(input())
a = list(map(int,input().split()))
b = [0]*1000001
list1 = list()
for i in a:
    if isPrime(i):
        b[i]+=1
for i in a:
    if b[i] > 0: 
        list1.append(i)
        list1.append(b[i])
        b[i]=0
for i in range(0,len(list1),2):
    print(list1[i],list1[i+1])

    