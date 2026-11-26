a = list(map(int, input().split()))
for i, b in enumerate(a):
    if b == 0:
      a[i] = 100
print(a)