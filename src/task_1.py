"""
Задача № 1 "Площадь и периметр квадрата"
"""
def area_of_square(side):
    if side < 0:
        return ValueError
    else:
        return side ** 2

def perimeter_of_square(side):
    if side < 0:
        return ValueError
    else:
        return side * 4


"""
Задача № 2 "Проверка логина и пароля"
"""
def check_auth(login: str, password: str):

    if login == 'admin' and password == 'password':
        result = 'Добро пожаловать'
    else:
        result = 'Доступ ограничен'

    return result


"""
Задача № 3 "Соберите уникальные имена преподавателей"
"""
def unigue_names(mentors):
    all_list = []
    for person in mentors:
        all_list.extend(person)
    all_names_list = []
    for mentor in all_list:
        name = mentor.split()[0]
        all_names_list.append(name)
    unique_names = set(all_names_list)
    all_names_sorted = sorted(unique_names)
    return f'Уникальные имена преподавателей: {", ".join(all_names_sorted)}'