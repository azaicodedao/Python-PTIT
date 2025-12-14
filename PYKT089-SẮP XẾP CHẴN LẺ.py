n = int(input())
s = []
while len(s) < n:
    s += [int(i) for i in input().split()]
chan = []
le = []
for i in s:
    if i % 2:
        le.append(i)
    else:
        chan.append(i)
le.sort(reverse=True)
chan.sort()
for i in s:
    if i % 2:
        print(le[0], end=" ")
        le.remove(le[0])
    else:
        print(chan[0], end=" ")
        chan.remove(chan[0])
