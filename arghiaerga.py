bf = input("Введите зашифрованный текст: ").lower()
al = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"

print("\nВсе возможные варианты расшифровки:\n")

# Перебираем каждый возможный сдвиг от 1 до 32
for shift in range(1, len(al)):
    res = []
    for char in bf:
        if char in al:
            idx = al.index(char)
            # Сдвигаем букву назад на текущее значение shift
            res.append(al[(idx - shift) % len(al)])
        else:
            # Пробелы и знаки препинания оставляем без изменений
            res.append(char)
            
    decoded = ''.join(res)
    print(f"Сдвиг {shift:2}: {decoded}")
