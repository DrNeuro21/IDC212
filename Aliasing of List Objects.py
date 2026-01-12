x = [10, 20, 30, 40]
y = x
print(id(x))
print(id(y))

y[2] = 787887

print(x)
print(id(x))
print(id(y))