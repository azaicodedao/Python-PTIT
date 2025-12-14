n = int(input())
a = []
while len(a) < n:
    a.extend(int(i) for i in input().split())
x = max(a)
s = set(a)
ans = []
for i in range(1, x + 1):
    if i not in s:
        ans.append(i)
if len(ans) == 0:
    print("Excellent!")
else:
    for i in ans:
        print(i, end="\n")
