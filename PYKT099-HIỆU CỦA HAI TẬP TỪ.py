f1 = open("DATA1.in", "r")
f2 = open("DATA2.in", "r")
a1 = sorted(f1.read().lower().split())
a2 = sorted(f2.read().lower().split())
s1 = set(a1)
s2 = set(a2)
ans1 = s1 - s2
ans2 = s2 - s1
print(*sorted(ans1))
print(*sorted(ans2))
