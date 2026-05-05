# 1. Создаю пустой, главный словарь
pets = {}

# 2. Запрашиваю данные у пользователя
pet_name = input("Введите имя питомца: ")
pet_type = input("Введите вид питомца: ")
pet_age = int(input("Введите возраст питомца: "))
owner_name = input("Введите имя владельца: ")

# 3. Добавляю данные в словарь. Ключом будет имя питомца, а значением - ещё один словарь
pets[pet_name] = {
    "Вид питомца": pet_type,
    "Возраст питомца": pet_age,
    "Имя владельца": owner_name
}

age = pets[pet_name]["Возраст питомца"]

if age % 10 == 1 and age % 100 != 11:
    year_string = "год"
elif 2 <= age % 10 <= 4 and (age % 100 < 10 or age % 100 >= 20):
    year_string = "года"
else:
    year_string = "лет"

# 4. Получаю данные через методы keys() и values() для вывода
info = list(pets[pet_name].values())

type_info = info[0]
age_info = info[1]
owner_info = info[2]

# 5. Финальный вывод
print(f'Это {type_info} по кличке "{pet_name}". '
      f'Возраст питомца: {age_info} {year_string}. '
      f'Имя владельца: {owner_info}')

# GitHub: https://github.com/lanaabozina/Topic_3_lesson_10.git