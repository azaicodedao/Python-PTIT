n, m = map(int, input().split())
a = [int(i) for i in input().split()]
b = [int(i) for i in input().split()]
x = sorted(set(a))
y = sorted(set(b))
if x == y:
    print("YES")
else:
    print("NO")
