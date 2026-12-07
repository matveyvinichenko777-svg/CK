def find_item_index(items, item):
    """Возвращает индекс первого вхождения товара в список или None, если товара нет."""
    for index, current_item in enumerate(items):
        if current_item == item:
            return index  # выходим на первом совпадении, дальше не ищем
    return None


items_list = ['яблоко', 'банан', 'апельсин', 'груша', 'киви', 'банан']

for find_item in ['банан', 'груша', 'персик']:
    index_item = find_item_index(items_list, find_item)
    if index_item is not None:
        print(f"Первое вхождение товара '{find_item}' имеет индекс {index_item}.")
    else:
        print(f"Товар '{find_item}' не найден в списке.")
