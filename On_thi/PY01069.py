from itertools import combinations, product

n = int(input())
a = ["2", "3", "5", "7"]
x = set(a)
for l in range(4, n + 1):
    for comb in product(a, repeat=l):
        if comb[-1] != "2" and set(comb) == x:
            print("".join(comb))
