import sys

sentences = []
for line in sys.stdin:
    s = line.strip()
    # kiểm tra có dấu ngắt câu chưa
    if s[-1] not in ".!?":
        s += "."

    # chuẩn hóa chữ
    s = s.lower()

    # tách từ -> loại nhiều khoảng trắng
    words = s[:-1].split()

    # ghép lại
    new_sentence = " ".join(words).capitalize() + s[-1]

    sentences.append(new_sentence)

for s in sentences:
    print(s)
