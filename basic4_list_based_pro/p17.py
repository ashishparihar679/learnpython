l1=[10,20,10,30,40,50,30,20]
# print(list(set(l1)))

# or
# print(list(dict.fromkeys(l1)))

# or 
# l2=[]
# for i in l1:
#     if i not in l2:
#         l2.append(i)
# print(l2)
#

# or
# if order is matter we need to use this method 
# if order is not matter we can use other method
for i in range(len(l1)-1):
    for j in range(i+1,len(l1)):
        if l1[i] == l1[j]:
            l1[j]=None
while l1.count(None)>0:
    l1.remove(None)
print(l1)