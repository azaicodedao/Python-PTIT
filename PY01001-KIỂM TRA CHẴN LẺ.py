a = int(input())
if a < 10:
    if a % 2 == 0:
        print("CHAN")
    else:
        print("LE")
else:
    while a >= 10:
        a //= 10
    if a % 2 == 0:
        print("CHAN")
    else:
        print("LE")