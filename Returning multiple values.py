def operations(a , b):
    total = a + b
    difference = a - b
    product = a * b
    division = a / b
    return total, difference, product, division

result = operations(150, 30)
print("Results")
for value in result:
    print(value)
