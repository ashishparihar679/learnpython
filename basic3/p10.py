n=int(input("ENTER THE NUMBER : "))
sum = 0
product = 1

while n>0:
    sum+=n/10
    product*=n%10
    n=n//10
if sum == product:
    print(f"{n} THE NUMBER IS SPY NUMBER")
else:
    print(f"{n} THE NUMBER IS SPY NOT NUMBER")

# palindrom
# 1 to n palindrom number