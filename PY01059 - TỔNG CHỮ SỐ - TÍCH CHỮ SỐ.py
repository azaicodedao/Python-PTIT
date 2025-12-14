t = int(input())
def check(n):
    for i in range(1,len(n),2):
        if n[i] != '0': return False
    return True
while  t:
    t-=1
    n = input()
    sum = 0
    mul = 1
    for i in range(0,len(n)):
        if i % 2 == 0 : sum+=int(n[i])
        if i % 2 == 1 and n[i] != '0': mul *= int(n[i])
    if check(n): mul = 0
    print(sum,mul)
