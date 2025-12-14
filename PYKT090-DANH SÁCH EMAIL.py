f = open("CONTACT.in", "r")
a = set()
for line in f:
    a.add(line.lower())
a = sorted(set(a))
for x in a:
    print(x)
