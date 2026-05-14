matrix = [[1,2,5],
          [5,3,4],
          [3,4,4]]

row = len(matrix)
column = len(matrix[0])

for i in range(0,row):
    for j in range(0,column):
        if i+j == row-1:
            print('*',end=' ')
        else:
            print(matrix[i][j],end=' ')
    print()