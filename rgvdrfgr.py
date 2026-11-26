import random
a = []
for i in range(10):
    a.append(random.randint(-5,15))
print(a)
#Задача 1
print("Задача 1: max(a)")
print(max(a))

#
print("Задача 2: ")
#b = list(a.count(0))
#for i in len(b):
 #   a.index(i,100)
#print(a)

#
print("")
print(a.count(10))


#
print("")
if 5 in a: 
    a.remove(5)
a.append(0)
print(a)