# n = int(input("ENTER THE NUMBER : "))
# for i in range(1,2*n+1,1):
#     if i%2 == 0:
#         print(i,end=" ")

# # ENTER THE NUMBER : 5
# # 2 4 6 8 10 

# ==========================================================================================
# n = int(input("ENTER THE NUMBER : "))
# for i in range(2,2*n+1,2):
#         print(i,end=" ")

# ENTER THE NUMBER : 5
# 2 4 6 8 10 

# # ==========================================================================================
# n = int(input("ENTER THE NUMBER : "))
# for i in range(1,2*n+1,1):
#     if i%2 != 0:
#         print(i,end=" ")

# ENTER THE NUMBER : 5
# 1 3 5 7 9 

# ==========================================================================================
# n = int(input("ENTER THE NUMBER : "))
# for i in range(1,n+1):
#     print(i**2,end=" ")

# ENTER THE NUMBER : 5
# 1 4 9 16 25 

# ==========================================================================================
# n = int(input("ENTER THE NUMBER : "))
# for i in range(2*n+1,0,-1):
#     if i%2 == 0:
#         print(i,end=" ")

# # ENTER THE NUMBER : 3
# # 6 4 2 


# ==========================================================================================
# n = int(input("ENTER THE NUMBER : "))
# even ,odd = 2 ,1
# for i in range(n):
#     if i%2 == 0:
#         print(i,end=" ")
#         even = +2
#     else:
#         print(i,end=" ")
#         odd = +2



# or

# ==========================================================================================
# n = int(input("ENTER THE NUMBER : "))
# for i in range(n):
#     if i%2 == 0:
#         print(i+2,end=" ")
#     else:
#         print(i,end=" ")


# ENTER THE NUMBER : 5
# 2 1 4 3 6 
# ==========================================================================================
n = int(input("ENTER THE NUMBER : "))
a,b=0,1
for i in range(n):
    print(a,end=" ")
    c=a+b
    a=b
    b=c

# ENTER THE NUMBER : 10
# 0 1 1 2 3 5 8 13 21 34
