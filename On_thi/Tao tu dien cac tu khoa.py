import json


def solve_problem(d):
    ds_key = []
    sum_nums = 0
    count_str = 0
    for x in d:
        if isinstance(d[x], (int, float)):
            sum_nums += d[x]
            if d[x] % 2 == 0:
                ds_key.append(x)
        else:
            count_str += 1
    return (ds_key, sum_nums, count_str)


t = int(input())
for _ in range(t):
    a = json.loads(input())
    print(solve_problem(a))
