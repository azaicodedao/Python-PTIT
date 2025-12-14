from itertools import product

N = int(input().strip())
digits = ['2', '3', '5', '7']
required = set(digits)

for L in range(4, N + 1):
    for comb in product(digits, repeat=L):
        # Không phải số chẵn
        if comb[-1] == '2':
            continue

        s = ''.join(comb)

        # Có đủ cả 2,3,5,7
        if set(s) == required:
            print(s)