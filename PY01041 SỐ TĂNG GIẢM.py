t = int(input())
def check(n):
    if len(n) < 3: return False
    x = len(n)
    peak = 0
    while peak+1 < x and n[peak] <n[peak+1]:
        peak+=1
    if peak == 0 or peak == x-1:
        return False
    for i in range(peak,x-1):
        if n[i] <= n[i+1] :
            return False
    return True


while t:
    t-=1
    n = input()
    if check(n): print("YES")
    else: print("NO")