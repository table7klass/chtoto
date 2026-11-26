a = list(map(int,input().split()))
x = int(input())
for i in range(len(a)):
    if a[i] == x:
        print(a.index(x))
    else:
        print(-1)