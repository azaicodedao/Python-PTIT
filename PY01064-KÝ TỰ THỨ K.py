len_s = [0] * 30


def Char_k(n, k):
    if k == len_s[n - 1] + 1:
        return chr(ord("A") + n - 1)
    elif k > len_s[n - 1] + 1:
        return Char_k(n - 1, k - (len_s[n - 1] + 1))
    else:
        return Char_k(n - 1, k)


t = int(input())
for i in range(1, 27):
    len_s[i] = len_s[i - 1] * 2 + 1
for _ in range(t):
    n, k = map(int, (input().split()))
    print(Char_k(n, k))
