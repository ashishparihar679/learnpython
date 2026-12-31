# str is palidrom or not 
# input = madam
# output = madam

def pali(n):
    if len(n) == 0:
        return "PALINDROM"
    elif n[0] != n[-1]:
        return "NOT PALINDROM"
    else:
        return pali(n[1:-1])
n = 'madam'
print(pali(n))

# reverse a string using recursion