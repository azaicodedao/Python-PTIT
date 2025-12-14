class Invoice:
    def __init__(self, id, name, old, new):
        self.id = f"KH{id:02d}"
        self.name = name
        self.old = old
        self.new = new
        s = new - old
        if s < 51:
            self.total = s * 100 * 1.02
        elif s < 100:
            self.total = (50 * 100 + (s - 50) * 150) * 1.03
        else:
            self.total = (50 * 100 + 50 * 150 + (s - 100) * 200) * 1.05
        self.tien = round(self.total)

    def out(self):
        print(self.id, self.name, self.tien)


n = int(input())
a = []
for i in range(n):
    name = input()
    id = i + 1
    old = int(input())
    new = int(input())
    a.append(Invoice(id, name, old, new))
a = sorted(a, key=lambda x: (-x.tien))
for x in a:
    x.out()
