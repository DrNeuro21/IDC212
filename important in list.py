'''
len
'''
m = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print(len(m))
'''
count
'''
marks = [100, 20, 80, 100, 80, 99, 90, 99]

print(marks.count(80))
print(marks.count(100))
print(marks.count(99))
print(marks.count(20))
print(marks.count(1000))

'''
index
'''
marks = [100, 20, 80, 100, 80, 99, 90, 99]

print(marks.index(20))
print(marks.index(100))
print(88 in marks)
print(99 in marks)

'''
max & min
'''
marks = (100, 20, 80, 100, 80, 99, 90, 99)
print(min(marks))
print(max(marks))

a , b , c = (11, 22, 33)
print("a=",a , "b=",b , "c=", c)