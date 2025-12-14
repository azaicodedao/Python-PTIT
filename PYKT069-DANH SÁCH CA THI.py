from datetime import datetime


class Cathi:
    def __init__(self, id, ngay, gio, phong):
        self.ma = f"C{id:03d}"
        self.ngay = ngay
        self.gio = gio
        self.phong = phong

    def out(self):
        print(self.ma, self.ngay, self.gio, self.phong)


f = open("CATHI.in", "r")
t = int(f.readline().strip())
a = []
for i in range(t):
    ngay = f.readline().strip()
    gio = f.readline().strip()
    phong = f.readline()
    a.append(Cathi(i + 1, ngay, gio, phong))
a.sort(key=lambda x: (datetime.strptime(x.ngay + " " + x.gio, "%d/%m/%Y %H:%M"), x.ma))
for x in a:
    x.out()
