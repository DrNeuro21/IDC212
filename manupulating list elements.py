'''
append
'''
fruits = []
fruits.append("Mango")
fruits.append("grapes")
fruits.append("apples")
print (fruits)

'''
multiplies
'''
multiples = []
for i in range(50):
    if i % 2 == 0:
        multiples.append(i)
print(multiples)        

'''
insert()
'''
n = [1, 2, 4, 5, 6]
n.insert(3, 3)
print(n)

'''
remove
'''

n = [1, 2, 4, 5, 6]
print(n)

n.remove(2)
print(n)

if 2 in n:
    n.remove(2)
else:
    print("2 not in list!")    

'''
pop
'''
n = [1, 2, 4, 5, 6]
n.pop()
print(n)

n = [1, 2, 4, 5, 6]
n.pop((2))
print(n)

'''
reverse
'''
n = [1, 2, 4, 5, 6]
n.reverse()
print(n)

'''
sort
'''
n = [6, 5, 4, 2, 1]
n.sort()
print(n)