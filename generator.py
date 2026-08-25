import random
#Генератор данных
class Generators:
    @staticmethod 
    def generate_valid_password(): #генератор пароля с валидными значениями
        return f'{random.randint(100000, 999999)}'

    @staticmethod
    def generate_invalid_password(): #генератор пароля с невалидными значениями
        return f'{random.randint(100, 999)}'

    @staticmethod
    def generate_login(): #генератор логина
        return f'Aidar_Yagafarov_51_{random.randint(100, 999)}@yandex.ru'

    @staticmethod
    def generate_name(): #генератор имени
        return f'Вася_{random.randint(100, 999)}'