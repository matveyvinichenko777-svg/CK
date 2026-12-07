list_players = ["Маша", "Петя", "Саша", "Оля", "Кирилл", "Коля"]

# Общее количество игроков и индекс середины списка
players_count = len(list_players)
middle_index = players_count // 2

# Делим список на две равные команды с помощью слайсирования
first_team = list_players[:middle_index]
second_team = list_players[middle_index:]

print(first_team)
print(second_team)
