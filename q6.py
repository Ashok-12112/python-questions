# find sum of the total number og given list

matrix = [[1,2,3],[3,4,5],[6,9,9]]
total = 0
for i in range(0,3):
    for j in range(0,3):
        total += matrix[i][j]
print(total)
        
    