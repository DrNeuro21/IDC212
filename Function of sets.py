
s = { 10, 20, 30, 40 }

s.add(50)
print(s)

s.update([60, 70])
print(s)

s = { 10, 20, 30, 40}
s1 = s.copy()
print(s1)

s = { 10, 20, 30, 40}
print(s.pop())
print(s)

s = { 10, 20, 30, 40}
print(s.remove(10))
print(s)

s = { 10, 20, 30, 40}
print(s.discard(100))
print(s)

s = { 10, 20, 30, 40}
print(s.clear())
print(s)
