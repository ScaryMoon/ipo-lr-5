#Стас
with open ("text.txt", "r", encoding="utf-8") as input_file: # Открываем исходный файл "text.txt" для чтения в кодировке UTF-8
    with open("output.txt", "w", encoding="utf-8") as output_file: # Открываем файл "output.txt" для записи в кодировке UTF-8
        for line in input_file: # Чтение файла построчно - цикл выполняется для каждой строки входного файла(text.txt)
            reversed_line = line.strip()[::-1] + '\n' # Удаление пробельных символов в начале и конце строки, разворот строки задом наперёд и добавление символа новой строки
            output_file.write(reversed_line) # Запись преобразованной строки в выходной файл(output.txt)