l1 = [56,200,3,-4,-23,700,45]
# o/p [45, 700, -23, -4, 3, 200, 56]

# metho 1
# buil in mathod
# print(l1[::-1])

# metho 2
# l1.reverse()
# print(l1)

# metho 3
# res =[]
# for i in range(len(l1)-1,-1,-1):
#     res.append(l1[i])

# print(res)

# metho 4
start = 0
end = len(l1)-1
while start < end:
    l1[start],l1[end]=l1[end],l1[start]
    start +=1
    end -=1
print(l1)




