numbers = [2, -93, -2, 8, None, -44, -1, -85, -14, 90, -22, -90, -100, -8, 38, -92, -45, 67, 53, 25]

# Находим позицию пропущенного элемента
none_index = numbers.index(None)

# Сумма считается по всем числам, кроме пропуска: берём срезы до и после него
sum_without_none = sum(numbers[:none_index]) + sum(numbers[none_index + 1:])

# Количество считается по всем элементам, включая пропуск
count_numbers = len(numbers)

average = sum_without_none / count_numbers
numbers[none_index] = average

print("Измененный список:", numbers)
