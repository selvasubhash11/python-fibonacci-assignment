a = 0
b = 1

print("First 30 Fibonacci numbers:")

for i in range(30):
    print(a, end=", " if i < 29 else "\n")
    c = a + b
    a = b
    b = c
