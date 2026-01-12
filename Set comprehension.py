s = {x * x for x in range(6)}
print(sorted(s))

s = {2 ** x for x in range(1,2,3)}
print(sorted(s, reverse=True))