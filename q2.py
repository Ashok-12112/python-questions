# check the given list is determines ascending order or descding order

def ascordesc(num):
    n = len(num)
    for i in range(0,n-1):
        if num[i] > num[i]+1:
            return False
    else:
        return True
    
l = [1,2,3,4,3,2,3,4,5,6,7]
result = ascordesc(l)
print(result)

