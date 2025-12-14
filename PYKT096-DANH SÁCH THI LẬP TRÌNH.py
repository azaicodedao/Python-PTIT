class Team:
    def __init__(self, ma, ten, trg):
        self.ma = f"Team{ma:02d}"
        self.ten = ten
        self.trg = trg


class TS:
    def __init__(self, id, ten, team, trg):
        self.ma = f"C{id:03d}"
        self.ten = ten
        self.team = team
        self.trg = trg

    def out(self):
        print(self.ma, self.ten, self.team, self.trg)


ds1, ds2 = [], []
n = int(input())
for i in range(n):
    team = input()
    trg = input()
    ds1.append(Team(i + 1, team, trg))
m = int(input())
for i in range(m):
    ten = input()
    ma_team = input()
    for x in ds1:
        if ma_team == x.ma:
            ds2.append(TS(i + 1, ten, x.ten, x.trg))
ds2.sort(key=lambda x: x.ten)
for x in ds2:
    x.out()
