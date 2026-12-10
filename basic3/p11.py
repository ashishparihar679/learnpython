
# Harshad Number

# 1. Sum of digits = 1 + 8 = 9
# 2. Divide the number by the sum = 18 ÷ 9 = 2
# 3. Remainder = 0
# Therefore, 18 is a Harshad Number.

# More Examples: 12, 18, 21, 24, 27, 36.

n = int(input("ENTER THE NUMBER: "))
temp = n
sum = 0

while temp > 0:
    sum += temp % 10
    temp //= 10

if n > 0 and n % sum == 0:
    print(f"{n} IS A HARSHAD NUMBER")
else:
    print(f"{n} IS NOT A HARSHAD NUMBER")
