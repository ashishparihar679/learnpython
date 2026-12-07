# neon Number
n=int(input("ENTER THE NUMBER : "))
temp=n**2
sum = 0

while temp>0:
    sum += temp%10
    temp//=10

if sum == n:
    print(f"{n} THE NUMBER IS neon NUMBER")
else:
    print(f"{n} THE NUMBER IS neon NOT NUMBER")

# palindrom
# 1 to n palindrom number