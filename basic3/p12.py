
# Neon Number

# 1. Square of 9 = 9 × 9 = 81
# 2. Sum of digits = 8 + 1 = 9
# 3. Sum = Original Number

n = int(input("ENTER THE NUMBER: "))

temp = n ** 2
sum = 0

while temp > 0:
    sum += temp % 10
    temp //= 10

if n >= 0 and sum == n:
    print(f"{n} IS A NEON NUMBER")
else:
    print(f"{n} IS NOT A NEON NUMBER")
