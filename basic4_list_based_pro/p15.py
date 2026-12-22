l1 =[10,20,10,100,10,40]
# print(l1.count(10))

target = int(input())
# cnt = 0
# for i in l1:
#     if i == target:
#         cnt+=1
# print(cnt)


# or
cnt = len([x for x in l1 if x==target])
print(cnt)