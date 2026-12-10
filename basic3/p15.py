# 1. \(1^2 + 9^2 = 1 + 81 = 82\)
# 2. \(8^2 + 2^2 = 64 + 4 = 68\)
# 3. \(6^2 + 8^2 = 36 + 64 = 100\)
# 4. \(1^2 + 0^2 + 0^2 = 1\)


# Happy Number

n = int(input("ENTER THE NUMBER: "))
temp = n

while temp != 1 and temp != 4:
    sum = 0

    while temp > 0:
        digit = temp % 10
        sum += digit ** 2
        temp //= 10

    temp = sum

if temp == 1:
    print(f"{n} IS A HAPPY NUMBER")
else:
    print(f"{n} IS NOT A HAPPY NUMBER")
