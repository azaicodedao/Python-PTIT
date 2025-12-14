n, m = map(int, input().split())
a = [int(i) for i in input().split()]
x = set(a)
b = [int(i) for i in input().split()]
y = set(b)
tmp = x & y
for i in sorted(tmp):
    print(i, end=" ")
print()
for i in sorted(x):
    if i not in tmp:
        print(i, end=" ")
print()
for i in sorted(y):
    if i not in tmp:
        print(i, end=" ")
