l1 = [3,4.5,'don',1+3j,4]
res = 0
for i in l1:
    # if type(i)==int or type(i)==float:
    if isinstance(i,(int,float,complex)):
        res += i
print(res)