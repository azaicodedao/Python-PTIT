t = int(input())
a = list(map(float,input().split()))
a_min = 11.0
a_max = 0.0
for i in a:
    a_min= min(i,a_min)
    a_max = max(i,a_max)
while a_min in a: a.remove(a_min)
while a_max in a :a.remove(a_max)
tb = 0.0
for i in  a:
    tb+=i
print(f"{(tb/len(a)):.2f}")
