# B1. Sắp xếp các đoạn theo x2[i] tăng dần
# B2. Đặt last_end = -1
# B3. Duyệt từng đoạn:
#     nếu x1[i] >= last_end:
#         chọn đoạn đó
#         last_end = x2[i]
# B4. Đếm số đoạn đã chọn
t = int(input())
for test in range(t):
    n = int(input())
    segment = []
    for _ in range(n):
        x1, x2 = map(int, input().split())
        segment.append((x1, x2))

    # Sắp xếp segment theo diem ket thuc
    segment.sort(key=lambda x: (x[1]))
    cnt = 0
    end = -1

    for x1, x2 in segment:
        if x1 >= end:
            cnt += 1
            end = x2
    print(cnt)
