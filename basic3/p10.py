
# - Sum = 1 + 2 + 3 = 6
# - Product = 1 × 2 × 3 = 6
n = int(input("ENTER THE NUMBER: "))

temp = n
sum = 0
product = 1

while n > 0:
    digit = n % 10
    sum += digit
    product *= digit
    n = n // 10

if sum == product:
    print(f"{temp} IS A SPY NUMBER")
else:
    print(f"{temp} IS NOT A SPY NUMBER")
