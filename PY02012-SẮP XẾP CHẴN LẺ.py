n = int(input())
s = []
while len(s) < n:
    s += list(map(int, input().split()))
chan = []
le = []
for i in s:
    if i % 2:
        le.append(i)
    else:
        chan.append(i)
le.sort(reverse=True)
chan.sort()
le_i = chan_i = 0
for i in range(n):
    if s[i] % 2 == 0:
        print(chan[chan_i], end=" ")
        chan_i += 1
    else:
        print(le[le_i], end=" ")
        le_i += 1
