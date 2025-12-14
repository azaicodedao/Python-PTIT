t = int(input())


def check(a1, x, a2, a3):
    if x == "+":
        return a1 + a2 == a3
    if x == "-":
        return a1 - a2 == a3
    if x == "*":
        return a1 * a2 == a3
    if x == "/":
        return a1 / a2 == a3


def create_a(a1):
    ans1 = []
    if a1[0] == "?":
        for i in range(1, 10):
            ans1.append(str(i) + a1[1])
    else:
        ans1.append(a1)
    ans2 = []
    if a1[1] == "?":
        for i in ans1:
            for j in range(10):
                ans2.append(i[0] + str(j))
    else:
        ans2 = ans1
    return ans2


def create_x(x):
    res = []
    if x != "?":
        res.append(x)
    else:
        res = ["+", "-", "*", "/"]
    return res


def solve(a1, x, a2, a3):
    x1 = create_a(a1)
    x2 = create_a(a2)
    x3 = create_a(a3)
    s = create_x(x)
    ok = 0
    for i in x1:
        for j in x2:
            for k in s:
                for l in x3:
                    if check(int(i), k, int(j), int(l)):
                        print(int(i), k, int(j), "=", int(l))
                        ok = 1
                        return

    if ok == 0:
        print("WRONG PROBLEM!")


for _ in range(t):
    s = input().split()
    a1, x, a2, a3 = s[0], s[1], s[2], s[4]
    solve(a1, x, a2, a3)
