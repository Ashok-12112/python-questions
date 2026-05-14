# from 1 to 100 , make a list of all prime numbers
def isprime(num):
    factor = 0 
    for i in range(1,num//2+1):
        if num % i == 0:
            factor += 1
    if factor == 1:
        return True
    else:
        return False
    
newlist = [i for i in range(1,100) if isprime(i)]
print(newlist)