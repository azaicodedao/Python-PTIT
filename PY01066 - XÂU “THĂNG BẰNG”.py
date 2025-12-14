t = int(input())
def check(n):
    s2 = n[::-1]
    for i in range (1,len(n)):
        if abs(ord(n[i])- ord(n[i-1])) != abs(ord(s2[i]) - ord(s2[i-1])): return False
    return True
while t:
    t-=1
    n = input()
    if check(n): print("YES")
    else: print("NO")