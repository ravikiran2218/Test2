def fibonacci(n):
    a = 0
    b = 1

    while n > 0:
        yield a
        a, b = b, a + b
        n = n - 1

for i in fibonacci(10):
    print(i, end=" ")
print()
f = fibonacci(10)

print(next(f))
print(next(f))
print(next(f))
print(next(f))