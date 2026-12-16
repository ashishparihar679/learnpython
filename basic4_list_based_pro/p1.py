# n = int(input("n: "))
# l1 = []
# for i in range(n):
#     l1.append(int(input(f"val {i+1}:")))
# print(l1)


n = int(input("n: "))
l1=[int(input(f"val {i+1} ")) for i in range(n)]
print(l1)