class Contact:
    def __init__(self, name, ngay, sdt):
        self.name = name
        self.hodem = " ".join(name.split()[:-1])
        self.ngay = ngay
        self.sdt = sdt
        self.ten = name.split()[-1]

    def out(self):
        return self.name + ": " + self.sdt + " " + self.ngay


f1 = open("SOTAY.txt")
f2 = open("DIENTHOAI.txt", "w")
inp = [line.strip() for line in f1.readlines()]
a = []
i = 0
while i < len(inp):
    if inp[i].startswith("Ngay"):
        ngay = inp[i][5:]
        i += 1
        continue
    name = inp[i]
    sdt = inp[i + 1]
    a.append(Contact(name, ngay, sdt))
    i += 2
a.sort(key=lambda x: (x.ten, x.hodem))
for x in a:
    f2.write(x.out() + "\n")
f2.close()
#  phai close f2
