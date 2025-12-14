# Cho xâu ký tự S chỉ chứa các số 0 và số 1. Hãy tìm đoạn con liên tiếp dài nhất mà chỉ chứa số 0
t = int(input())
for _ in range(t):
    s = input()
    cnt = 0
    ans = 0
    for x in s + " ":
        if x == "0":
            cnt += 1
        else:
            ans = max(ans, cnt)
            cnt = 0
    print(ans)
