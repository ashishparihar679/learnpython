n = int(input())
if n == 1 or n == 0 or n<0:
    print("Not a prime number")
    exit()
factors =[]
# factors =0
for val in range(2,n//2+1):
    if n%val==0:
        # factors+=1
        factors.append(val)
if len(factors) ==0:
    print("prime number")
else:
    print("not prime number")