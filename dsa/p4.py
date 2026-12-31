# program to display binary pf a given number using recursion
def btd(n):
    if n > 1:
        btd(n // 2)
    print(n % 2, end='')


n = 10
btd(n)