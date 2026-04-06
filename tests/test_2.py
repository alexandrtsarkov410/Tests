import pytest
import requests
from src.task_2 import create_folder, check_exist_folder

"""
Тестирования для создания папки на Яндекс.диске
"""
class TestCreateFolder:

    # Пропускаем ошибку 409, если папка уже существует
    @pytest.mark.skipif(create_folder('foto', '') == 409, reason='Path already exists')
    def test_status_code_201(self):
        self.folder = 'foto'
        result = create_folder(self.folder, '')
        assert result == True, f"Папка '{self.folder}' была создана"
        assert check_exist_folder(self.folder, '') == True, "Папка не найдена"

    # Проверяем наличие папки на яндекс.диске
    def test_status_code_200(self):
        self.folder = 'foto'
        assert check_exist_folder(self.folder, '') == True, "Папка не найдена"

    # Проверяем возможность создания папки с заданным именем
    def test_status_code_409(self):
        self.folder = 'foto'
        assert check_exist_folder(self.folder, '') == False, "Папка существует"