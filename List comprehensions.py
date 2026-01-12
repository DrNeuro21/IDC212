squares = [x*x for x in range(1,9)]
print(squares)

powers = [3 ** x for x in range(1,9)]
print(powers)

evens = [x for x in squares if x % 2 == 0]
print(evens)