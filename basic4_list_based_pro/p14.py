l1 = [7,45,18,3,10]
l2 = [35,7,45,18,100,105]

# print(list(set(l1)&set(l2))) # [18, 45, 7]

# or
result =[]
cnt=0
for i in l1:
    if i in l2:
            result.append(i)
            
print(result)

# # or
# result =[]
# cnt=0
# for i in l1:
#     # if i in l2:
#     if i in l2:
#         cnt+=1
#         if cnt >= 1:
#             result.append(i)
#             cnt = 0
# print(result)