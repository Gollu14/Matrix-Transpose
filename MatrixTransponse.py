#Initializing matrices
x = [[7, 5, 9],
    [3, 4, 9],
    [2, 6, 3]]

answer = [[0, 0, 0],
        [0, 0, 0],
        [0, 0, 0]]

for i in range(len(x)):
    for j in range(len(x[0])):
        # transpose matrix
        answer[i][j] = x[j][i]

for r in answer:
    print(r)
