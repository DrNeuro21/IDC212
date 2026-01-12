x = [10, 20, 30, 40]
y = x[:]

y[1] = 1234

print(x)
print(y)
print(id(x))
print(id(y))