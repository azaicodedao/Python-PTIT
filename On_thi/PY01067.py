from collections import deque


def check(n):
    if n.count("2") <= len(n) / 2:
        return False
    return True


ans = []
q = deque()
q.append("1")
q.append("2")
while len(ans) < 1000:
    x = q.popleft()
    if check(x):
        ans.append(x)
    q.append(x + "0")
    q.append(x + "1")
    q.append(x + "2")
t = int(input())
for _ in range(t):
    a = int(input())
    print(*ans[:a])
