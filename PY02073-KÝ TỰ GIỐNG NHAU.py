class Data:
    def __init__(self, x, y):
        self.x = x  # char
        self.y = y  # time


# Dijkstra
t = int(input())
for _ in range(t):
    n = int(input())
    x, y, z = map(int, input().split())
    cost, q = [-1] * 105, []
    q.append(Data(0, 0))
    cost[0] = 0
    while len(q) > 0:
        u = q[-1]
        q.pop()
        if u.x + 1 < 105 and (cost[u.x + 1] == -1 or cost[u.x + 1] > u.y + x):
            cost[u.x + 1] = u.y + x
            q.append(Data(u.x + 1, cost[u.x + 1]))
        if u.x - 1 > 0 and (cost[u.x - 1] > u.y + y or cost[u.x - 1] == -1):
            cost[u.x - 1] = u.y + y
            q.append(Data(u.x - 1, u.y + y))
        if u.x * 2 < 105 and (cost[u.x * 2] == -1 or cost[u.x * 2] > u.y + z):
            cost[u.x * 2] = u.y + z
            q.append(Data(u.x * 2, u.y + z))
    print(cost[n])
