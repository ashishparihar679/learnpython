# - First digit: \(1^1 = 1\)
# - Second digit: \(3^2 = 9\)
# - Third digit: \(5^3 = 125\)
# Sum = 1 + 9 + 125 = 135

# Therefore, 135 is a Disarium Number.

# More examples: 1, 2, 3, 4, 5, 6, 7, 8, 9, 89, 135, 175.


# Disarium Number

n = int(input("ENTER THE NUMBER: "))
temp = n
sum = 0
power = len(str(n))

while temp > 0:
    digit = temp % 10
    sum += digit ** power
    temp //= 10
    power -= 1

if sum == n:
    print(f"{n} IS A DISARIUM NUMBER")
else:
    print(f"{n} IS NOT A DISARIUM NUMBER")
