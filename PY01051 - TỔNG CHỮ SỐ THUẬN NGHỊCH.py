t = int(input())
def TN(n):
    sum = 0
    for i in n:
        sum+= int(i)
    if sum < 9 : return False
    if str(sum) != str(sum)[::-1] : return False
    return True
while t:
    t-=1
    n = input()
    if TN(n): print("YES")
    else: print("NO")