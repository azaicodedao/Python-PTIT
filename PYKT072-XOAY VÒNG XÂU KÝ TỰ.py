def rotate(s):
    return s[1:] + s[0]


n = int(input())
a = []
ans = 1e9
a = [input().strip() for _ in range(n)]
tmp = [a[0][i:] + a[0][:i] for i in range(len(a[0]))]
for item in tmp:
    cnt = 0
    ok = 1
    for s in a:
        dx2 = s + s
        pos = dx2.find(item)
        if pos == -1 or pos >= len(item):
            ok = 0
            break
        else:
            cnt += pos
    if ok:
        ans = min(ans, cnt)
    else:
        ans = -1
        break

print(ans)

# Chọn S0 = chuỗi đầu tiên.
# Tạo tất cả M xoay vòng của S0, lưu vào rotations.
# Với mỗi target trong rotations,
# với từng chuỗi S[i], tìm xem phải xoay bao nhiêu bước để thành target.
# 👉 mẹo: kiểm tra target có xuất hiện trong (S[i] + S[i]) hay không!
# Nếu có, vị trí đầu tiên chính là số bước xoay.
# Nếu không, tức là không thể biến đổi S[i] thành target.
# Cộng tổng các bước lại → lấy min.
