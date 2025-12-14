t = int(input())
for _ in range(t):
    a = [int(i) for i in input()]
    tic, tong = 1, 0
    for i in range(len(a)):
        if i % 2 == 0 and a[i]:
            tic *= a[i]
        if i % 2:
            tong += a[i]
    if tong:
        print(f"{(tic/tong):.6f}")
    else:
        print("INVALID")
