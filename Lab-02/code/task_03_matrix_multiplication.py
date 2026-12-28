a = [[1, 0, 0],
     [0, 1, 0],
     [0, 0, 1]]

b = [[1, 2, 3],
     [4, 5, 6],
     [7, 8, 9]]

def matrix_multiply(a, b):
    rows_a, cols_a = len(a), len(a[0])
    cols_b = len(b[0])

    result = [[0] * cols_b for _ in range(rows_a)]

    for i in range(rows_a):
        for j in range(cols_b):
            for k in range(cols_a):
                result[i][j] += a[i][k] * b[k][j]

    return result

for row in matrix_multiply(a, b):
    print(row)

# a is the identity matrix, so the result is b unchanged.
