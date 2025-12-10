#Стас
with open ("text.txt", "r", encoding="utf-8") as file: # Открываем файл text.txt в режиме чтения
    text = file.read() # Читаем всё содержимое файла
    words = text.split() # Разделяем текст на отдельные слова (по пробелам)
    word_count = len(words) # Считаем количество слов в списке
print("Количество слов в файле:", word_count) # Выводим результат