class KH:
    def __init__(self, id, ten, loai, dau, cuoi):
        self.ma = f"KH{id:02d}"
        self.ten = ten
        tt = int(cuoi) - int(dau)

        if loai == "A":
            self.dm = 100
        elif loai == "B":
            self.dm = 500
        else:
            self.dm = 200
        # Tính tiền trong định mức:
        if tt < self.dm:
            self.tien_trg_dm = tt * 450
        else:
            self.tien_trg_dm = self.dm * 450
        # Tiền vượt định mức
        self.tien_v_dm = 0
        if tt > self.dm:
            self.tien_v_dm = (tt - self.dm) * 1000
        # VAT
        self.vat = self.tien_v_dm // 20
        self.nop = self.tien_trg_dm + self.tien_v_dm + self.vat

    def out(self):
        print(self.ma, self.ten, self.tien_trg_dm, self.tien_v_dm, self.vat, self.nop)


n = int(input())
ds = []
for i in range(n):
    tmp = input().strip().lower().split()
    ten = " ".join(x.capitalize() for x in tmp)
    s = input().split()
    ds.append(KH(i + 1, ten, s[0], s[1], s[2]))
ds.sort(key=lambda x: -x.nop)
for x in ds:
    x.out()
