t = int(input())
for _ in range(t):
    a = [int(i) for i in input().split()]
    b = [int(i) for i in input().split()]
    if len(a) != len(b):
        print("INVALID")
        continue
    intersection = set(a) & set(b)
    union = set(a) | set(b)
    print(f"{(len(intersection)/len(union)):.5f}")
