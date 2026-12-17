l1 = [10,3,5,0,2,0,5,0]
res1 = 0
res2 = 0
res3 = 0
for i in l1:
    if i == 0:
        res1+=1
    if i %2==0 and i != 0:
        res2+=1
    if i %2!=0:
        res3+=1
print(res1,res2,res3)
