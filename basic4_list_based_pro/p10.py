l1 = [5,9,2,5,63,4,78,62,1,5]
max=l1[0]
smax=l1[1]
if len(l1)>0:
    for i in l1:
        if max<i:
            max = i
if len(l1)>0:
    for i in l1:
        if smax<i :
            smax = i