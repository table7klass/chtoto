a = list(map(int,input().split()))
A = int(input())
B = int(input())
for i in range(len(a)):
    if a[i] == A:
        a[i] = B
print(a)