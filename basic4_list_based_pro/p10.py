l1 = [5, 90, 80, 70]
max=l1[0]
smax=l1[1]
if len(l1)>0:
    for i in l1:
        if max<i:
            smax = max
            max = i
        elif smax < i and max >i:
            smax = i
        

print(max)
print(smax)