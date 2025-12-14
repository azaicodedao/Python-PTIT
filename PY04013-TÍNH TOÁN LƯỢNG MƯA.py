from datetime import datetime


class Tram:
    def __init__(self, id, name, rain, time):
        self.id = f"T{id:02d}"
        self.name = name
        self.mua = rain
        self.time = time
        self.tb = rain / self.time

    def out(self):
        print(f"{self.id} {self.name} {self.tb:.2f}")


a = {}
list_tram = []
t = int(input())
for i in range(1, t + 1):
    name = input()
    start = datetime.strptime(input(), "%H:%M")
    end = datetime.strptime(input(), "%H:%M")
    rain = float(input())
    if name not in a:
        a[name] = [i, rain, (end - start).seconds / 3600]
    else:
        a[name][1] += rain
        a[name][2] += (end - start).seconds / 3600
for i in a:
    list_tram.append(Tram(a[i][0], i, a[i][1], a[i][2]))
for x in list_tram:
    x.out()
