t = (x ** 2 for x in range (1,9))
print(type(t))

for val in t:
    print(val)

t = tuple(x **x for x in range(1,4))
print(type(t))

for val in t:
    print(val)