a = list(map(int,input().split()))
b=int(input())
result = [x for x in a if x b]
if result:
    print(*result)
else:
    print('нет элемента')