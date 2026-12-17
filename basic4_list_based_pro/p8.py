# l1 = [56,200,3,-4,-23,700,45]
# # l1.sort()
# # print(l1[-1])

# if len(l1)>0:
#     max=l1[0]
#     for i in l1:
#         if i > max:
#             max = i
# print(max)

l1 = [56,200,3,-4,-23,700,45]
# l1.sort()
# print(l1[-1])

if len(l1)>0:
    min=l1[0]
    for i in l1:
        if i < min:
            min = i
print(min)