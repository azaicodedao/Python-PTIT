import math


def euclidean(a, b):
    ans = 0
    for i in range(len(a)):
        ans += (int(a[i]) - int(b[i])) ** 2
    ans = round(math.sqrt(ans), 5)
    return ans


def manhattan(a, b):
    ans = sum(abs(int(a[i]) - int(b[i])) for i in range(len(a)))
    return ans


def jaccard(a, b):
    x = set(a)
    y = set(b)
    inter = x & y
    uni = x | y
    return round(len(inter) / len(uni), 5)


def minkowski(a, b, p):
    ans = sum(abs(int(a[i]) - int(b[i])) ** p for i in range(len(a)))
    ans = ans ** (1 / p)
    return ans


t = int(input())
for _ in range(t):
    s = input()
    a = input().split()
    b = input().split()
    if len(a) != len(b):
        print("Invalid")
        continue
    else:
        if s == "euclidean":
            print(euclidean(a, b))
        elif s == "manhattan":
            print(manhattan(a, b))
        elif s == "jaccard":
            print(jaccard(a, b))
        elif s == "minkowski":
            p = int(input())
            print(minkowski(a, b, p))
