# ip : n= 89321
# op : 23 sum of n no without loop

n= 89321
def sumofdigit(n):
    if n==0:
        return 0
    else:
        return n%10 + sumofdigit(n//10)
print(sumofdigit(n))
