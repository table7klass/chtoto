import itertools

al = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"

bf = input("Введите зашифрованный текст: ").lower()
max_len = int(input("Максимальная длина ключа (рекомендуется 1-3): "))

print("\nВсе возможные варианты:\n")

for length in range(1, max_len + 1):
    for key_tuple in itertools.product("0123456789", repeat=length):
        key = "".join(key_tuple)
        
        decrypted = []
        key_idx = 0
        for char in bf:
            if char in al:
                shift = int(key[key_idx % length])
                idx = al.index(char)
                decrypted.append(al[(idx - shift) % len(al)])
                key_idx += 1
            else:
                decrypted.append(char)
                
        print(f"Ключ {key}: {''.join(decrypted)}")
