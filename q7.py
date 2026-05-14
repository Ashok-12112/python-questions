matrix = [[1,2,3,5],[6,5,3,4],[3,4,5,4]]

row = len(matrix)
column = len(matrix[0])

for i in range(0,row):
    for j in range(0,column):
        if i >= j:
            print(matrix[i][j],end=' ')
        else:
            print('*' , end=' ')
    print()