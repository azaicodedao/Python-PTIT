class Gamer:
    def __init__(self, id, name, timein, timeout):
        self.id = id
        self.name = name
        self.time = self.to_minutes(timeout) - self.to_minutes(timein)
        self.h = self.time // 60
        self.m = self.time % 60

    def to_minutes(self, x):
        h, m = map(int, x.split(":"))
        return h * 60 + m

    def __str__(self):
        return f"{self.id} {self.name} {self.h} gio {self.m} phut"


n = int(input())
a = []
while n:
    n -= 1
    id = input()
    name = input()
    timein = input()
    timeout = input()
    a.append(Gamer(id, name, timein, timeout))
a.sort(key=lambda x: -x.time)
for x in a:
    print(x)
