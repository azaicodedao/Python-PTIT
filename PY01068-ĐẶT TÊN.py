n, k = map(int, input().split())
s = set(input().split())
n = len(s)
s = sorted(s)
ans = []
x = [0] * (k + 1)


def out_name(i):
    for j in range(x[i - 1] + 1, n - k + i + 1):
        x[i] = j
        ans.append(s[j - 1])
        if i == k:
            print(" ".join(ans))
        else:
            out_name(i + 1)
        ans.pop()


out_name(1)
