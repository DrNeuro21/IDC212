t = (10, 5, 19, 20, 16)
res1 = sorted(t)
print(res1)
print(type(res1))

res2 = sorted(t, reverse=True)
print(res2)
print(type(res2))

res3 = tuple(sorted(t))
print(res3)
print(type(res3))

'''
sorted tuple returns LIST
'''