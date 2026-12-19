n = int(input())
l1 = list(map(int,input().split()))
res1,res2 = 0,0
for i in l1:
    if i%2==0:
        res1+=i
    else:
        res2+=i
print(res1,res2)

# o/p
# 5
# 3 4 8 7 3
# 12 13