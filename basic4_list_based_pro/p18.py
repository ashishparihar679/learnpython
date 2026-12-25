# i_p = [1,2,3,1,2,22,2,2,2,2,2,2,4,42,1,7,7,10]
i_p = [10,20,10,20,20,30]

val = 0
total = 0
cnt = 0
for i in range(len(i_p)):
    for j in range(len(i_p)):
        if i_p[i]==i_p[j]:
            cnt += 1
    if cnt > total:
        val = i_p[i]
        total = cnt
    cnt=0

print(val)
print(total)
print(total)
    
