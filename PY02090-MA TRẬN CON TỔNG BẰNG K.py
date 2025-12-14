def count_submatrices(matrix, N, M, K):
    count = 0
    for left in range(M):
        row_sum = [0] * N
        for right in range(left, M):
            for row in range(N):
                row_sum[row] += int(matrix[row][right])
            sum_count = {0: 1}
            current_sum = 0
            for sum_value in row_sum:
                current_sum += sum_value
                if (current_sum - K) in sum_count:
                    count += sum_count[current_sum - K]
                sum_count[current_sum] = sum_count.get(current_sum, 0) + 1
    return count


T = int(input())
for _ in range(T):
    N, M, K = map(int, input().split())
    matrix = [input().strip() for _ in range(N)]
    result = count_submatrices(matrix, N, M, K)
    print(result)
