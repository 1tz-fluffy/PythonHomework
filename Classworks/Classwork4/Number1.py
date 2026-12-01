def f(n, d=2):
    if d * d > n:
        return True
    if n % d == 0:
        return False
    return f(n, d + 1)

n = int(input())
if f(n):
    print("простое")
else:
    print("составное")

