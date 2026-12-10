# 1 + 2 + 3 = 6
n=int(input("ENTER THE NUMBER : "))
sum = 0
for i in range(1,n//2+1):
    if n%i ==0:
        sum +=i
if sum == n:
    print(f"{n} THE NUMBER IS PERFACT NUMBER")
else:
    print(f"{n} THE NUMBER IS PERFACT NOT NUMBER")

# palindrom
# 1 to n palindrom number