a = input()
s = list(a)
print(s)

b = 3
al = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"

for i in range(len(s)):
    if s[i] in al:
        idx = al.index(s[i])
        s[i] = al[(idx+b) % len(al)]
        
bf = ''.join(s)
print(bf)
bfl = list(bf)

for i in range(len(bfl)):
    if bfl[i] in al:
        idx2 = al.index(bfl[i])
        bfl[i] = al[(idx2-b) % len(al)]

bff = ''.join(bfl)



print(bff)