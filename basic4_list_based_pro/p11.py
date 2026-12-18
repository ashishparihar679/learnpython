l1 = [12,6,88,258,56,26,2,62,15,5]
print(l1)
# start=0
# end=len(l1)-1
# while start < end:
#     l1[start] , l1[end] = l1[end], l1[start]
#     start += 1
#     end -=1 
# print(l1)

# BY USING BUILT IN METHOD
# newl1=[]
# for i in range(len(l1)-1,-1,-1):
#     newl1.append(l1[i])
# print(newl1)

print(l1[::-1])


