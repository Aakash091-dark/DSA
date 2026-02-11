def toeplitz(matrix):

    x = len(matrix)
    y = len(matrix[0])

    for i in range(1, x):
        for j in range(1, y):
            if matrix[i][j] != matrix[i - 1][j - 1]:
                return False
    return True

matrix = [[1, 2, 3, 4], [5, 1, 2, 3], [9, 5, 1, 2]]
print(toeplitz(matrix))