# - Number = 25
# - Square = 25 × 25 = 625
# - 625 ends with 25.
# Therefore, 25 is an Automorphic Number.

# More examples: 1, 5, 6, 25, 76, 376, 625.

# Automorphic Number
n=int(input("ENTER THE NUMBER : "))
temp=n

sum = 0

while temp>0:
    sum += temp%10
    temp//=10

if sum == n:
    print(f"{n} THE NUMBER IS diserium NUMBER")
else:
    print(f"{n} THE NUMBER IS diserium NOT NUMBER")

# palindrom
# 1 to n palindrom number