from collections import deque

save = []
q = deque()
q.append("1")
q.append("2")


def gen():
    while len(save) < 1000:
        s = q.popleft()
        if s.count("2") > len(s) / 2:
            save.append(s)
        q.append(s + "0")
        q.append(s + "1")
        q.append(s + "2")


t = int(input())
gen()
for _ in range(t):
    n = int(input())
    for i in range(n):
        print(save[i], end=" ")
    print()
