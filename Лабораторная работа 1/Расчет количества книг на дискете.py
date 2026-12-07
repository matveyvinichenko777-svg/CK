BYTES_PER_CHAR = 4  # для хранения кода одного символа нужно 4 байта

disk_size_mb = 1.44  # информационный объём дискеты, Мб

pages = 100  # количество страниц в книге
lines = 50  # число строк на странице
chars = 25  # количество символов в строке

# Размер одной книги в байтах
total_chars = pages * lines * chars
book_size_bytes = total_chars * BYTES_PER_CHAR

# Переводим объём дискеты в байты: 1 Мб = 1024 Кб, 1 Кб = 1024 байта
disk_size_bytes = disk_size_mb * 1024 * 1024

# Целое число книг, которые помещаются на дискету
books_count = int(disk_size_bytes // book_size_bytes)

print("Количество книг, помещающихся на дискету:", books_count)
