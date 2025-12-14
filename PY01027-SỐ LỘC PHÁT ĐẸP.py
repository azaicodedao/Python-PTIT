s = input()
if s.count("6") - s.count("68") + (s.count("68") - s.count("688")) * 2 + s.count(
    "688"
) * 3 == len(s):
    print("YES")
else:
    print("NO")
