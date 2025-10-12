matrix = [[1,2,3],[4,5,6],[7,8,9]]
print(matrix)
print(len(matrix)) #rows
print(len(matrix[0])) #columns

print(matrix[2][0])
for i in range(3):
    for j in range(3):
        print(matrix[i][j],end = " ")
    print("\n")

matrixA = [[6,7],[5,9]]
matrixB = [[-5,8],[4,5]]
sum = [[0,0],[0,0]]

for i in range(2):
    for c in range(2):
        sum[i][c] = matrixA[i][c] + matrixB[i][c]
for i in range(2):
    for c in range(2):
        print(sum[i][c],end = " ")
    print("\n")
