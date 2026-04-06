import requests

"""
Задание № 2. Создание папки на Яндекс.диске
"""
def create_folder(folder_name, ya_token):
    url = 'https://cloud-api.yandex.net/v1/disk/resources'
    headers = {'Authorization': f'OAuth {ya_token}'}
    params = {'path': folder_name}
    response = requests.put(url=url,
                            headers=headers,
                            params=params)
    return response.status_code == 201

# Проверка существования папки с этим названием
def check_exist_folder(folder_name, ya_token):
    if not isinstance(folder_name, str):
        raise TypeError("Имя папки должно быть строкой")

    url = 'https://cloud-api.yandex.net/v1/disk/resources'
    headers = {'Authorization': f'OAuth {ya_token}'}
    params = {'path': folder_name}
    response = requests.get(url=url,
                            headers=headers,
                            params=params)
    return response.status_code == 200