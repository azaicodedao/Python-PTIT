n = int(input())
a = [int(i) for i in input().split()]
a.sort()
prod2 = max(a[0] * a[1], a[-1] * a[-2])
prod3 = max(a[0] * a[1] * a[-1], a[-1] * a[-2] * a[-3])
print(max(prod2, prod3))
