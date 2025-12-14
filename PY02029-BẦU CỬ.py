n, m = map(int, input().split())
s = [int(i) for i in input().split()]
a = sorted(set(s))
tc = max(s.count(i) for i in a)
a.sort(key=lambda x: (-s.count(x), x))
ok = 0
for i in a:
    if s.count(i) < tc:
        print(i)
        ok = 1
        break
if ok == 0:
    print("NONE")
