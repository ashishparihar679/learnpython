l1 = [0,1,15,0,10,0]
# [1,15,10,0,0,0]



# l2 = [] 
# cnt=0
# for val in l1:
#     if val>0:
#         l2.append(val)
#     if val==0:
#         cnt +=1

# for i in range(len(l2),cnt+len(l2),1):
#     l2.append(0)


# # print(cnt)
# # print(l2)
# # print(len(l2))
# print(l2)

result = []
for i in l1:
    if i !=0:
        result.append(i)

print(result + [0]*(len(l1)-len(result)))