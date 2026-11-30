a = 0
b = 1
numbers = []
start=int(input("Enter a Starting Point : "))
end=int(input("Enter a End Point :"))
for i in range(end + 1):
    if i >= start:
        numbers.append(a)

    c = a + b
    a = b
    b = c

print(numbers)