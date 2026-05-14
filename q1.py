# # find the largest number in list 
# l = [1,23,5,6,4,345,74,564,9898]
# largest = l[0]
# for i in l :
#     if i > largest:
#         largest = i
# print(largest)








def maxnum(lis):
    maxi = lis[0]
    for i in lis:
        if maxi < i:
            maxi = i 
    print(maxi)
        
l = [1111,2,3,2,45,232]


maxnum(l)


















