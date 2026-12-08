# Hashads Number
n=int(input("ENTER THE NUMBER : "))
temp=n
sum = 0

while temp>0:
    sum += temp%10
    temp//=10

if n % sum == 0:
    print(f"{n} THE NUMBER IS Hashads NUMBER")
else:
    print(f"{n} THE NUMBER IS Hashads NOT NUMBER")
    print(f"{n} THE NUMBER IS Hashads NOT NUMBER")
    print(f"{n} THE NUMBER IS Hashads NOT NUMBER")
    print(f"{n} THE NUMBER IS Hashads NOT NUMBER")

# palindrom
# 1 to n palindrom number