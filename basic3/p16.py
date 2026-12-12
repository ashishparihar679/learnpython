a = int(input("input1 : "))
b = int(input("input2 : "))
hcf = 1
for i in range(1,1001):
    if a % i ==0 and b % i == 0:
        hcf = i
        # print(i,end=" ")
print(hcf)

# n1= int(input("input1 : "))
# n2= int(input("input2 : "))
# hcf=1
# for i in range(2,min(n1,n2)+1):
#     if n1%i==0 and n2%i==0:
#         hcf=i
# print(hcf)
# print(hcf)
# print(hcf)
# print(hcf)