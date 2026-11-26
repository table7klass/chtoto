al = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"

text = input("Введите текст: ").lower()
key = input("Введите числовой ключ (например, 31415): ")

# Защита от пустого ключа
if not key.isdigit():
    print("Ошибка: ключ должен состоять только из цифр!")
    exit()

# --- ШИФРОВАНИЕ ---
encrypted = []
key_idx = 0  # Отдельный счетчик для цифр ключа

for char in text:
    if char in al:
        shift = int(key[key_idx % len(key)])
        idx = al.index(char)
        encrypted.append(al[(idx + shift) % len(al)])
        key_idx += 1  # Двигаем ключ только на буквах
    else:
        encrypted.append(char)

bf = ''.join(encrypted)
print("Зашифровано:", bf)

# --- РАСШИФРОВКА ---
decrypted = []
key_idx = 0

for char in bf:
    if char in al:
        shift = int(key[key_idx % len(key)])
        idx = al.index(char)
        decrypted.append(al[(idx - shift) % len(al)])
        key_idx += 1
    else:
        decrypted.append(char)

bff = ''.join(decrypted)
print("Расшифровано:", bff)
