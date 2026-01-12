n = int(input("Enter a number :"))

product = 1

for i in range(1, 11):
    multiply = n * i
    product *= multiply

    print("Step", i, ":Multiply by", n, "product =", product)