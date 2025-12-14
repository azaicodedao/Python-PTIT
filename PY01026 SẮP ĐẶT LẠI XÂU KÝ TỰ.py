def check(s1, s2):
    s = set(s1)
    if len(s2) != len(s1):
        return False
    for j in s:
        if s1.count(j) != s2.count(j):
            return False
    return True


t = int(input())
for i in range(t):
    s1 = input()
    s2 = input()
    if check(s1, s2):
        print(f"Test {i+1}: YES")
    else:
        print(f"Test {i+1}: NO")
