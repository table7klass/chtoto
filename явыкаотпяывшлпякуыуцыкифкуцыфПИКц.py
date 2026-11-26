nums = list(map(int, input().split()))
s = int(input())

seen = set()
found = False

for x in nums:
    if (s - x) in seen:
        found = True
        break
    seen.add(x)

print("YES" if found else "NO")
