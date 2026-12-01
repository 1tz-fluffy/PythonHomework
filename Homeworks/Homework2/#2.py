def f(n, d=2):
    if d * d > n:
        if n > 1:
            print(n)
        return
    if n % d == 0:
        print(d)
        f(n / d, d)
    else:
        f(n, d + 1)

n = int(input())
f(n)
