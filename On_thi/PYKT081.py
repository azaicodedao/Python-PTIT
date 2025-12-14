t = int(input())
for _ in range(t):
    s = [i for i in input().split(".")]
    if len(s) != 4:
        print("NO")
        continue
    ok = 1
    for x in s:
        if not x.isdigit():  # kiem tra co phai so hay khong
            ok = 0
            break
        if int(x) < 0 or int(x) > 255:
            ok = 0
            break
    if ok:
        print("YES")
    else:
        print("NO")
