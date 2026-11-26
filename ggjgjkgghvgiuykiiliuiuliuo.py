import random
a = []
b = []
for i in range(15):
    a.append(random.randint(1,15))
    
print(a)
print(len(a))
a.remove(a[5])
a.remove(a[7])
print(len(a))
for i in a:
    if i > 10:
        b.append(i)
print(b)
print(sum(b))