import random
a = []
for i in range(10):
    a.append(random.randint(-15,15))
    
print(a)
a.remove(a[0])
a.append(100)
print(a)