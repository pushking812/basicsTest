# Примеры преобразования типов в Python
    
import time

def test_types_conversion():
       # Основной код программы
    # int() - преобразование к целому числу
    print(int("42"))           # 42
    print(int(3.99))           # 3 (дробная часть отбрасывается)
    print(int(True))           # 1
    print(int(False))          # 0
    # print(int("hello"))      # ValueError: invalid literal for int()

    # float() - преобразование к числу с плавающей точкой
    print(float("3.14"))       # 3.14
    print(float(10))           # 10.0
    print(float(True))         # 1.0

    # str() - преобразование к строке
    print(str(42))             # "42"
    print(str(3.14))           # "3.14"
    print(str(True))           # "True"
    print(str([1, 2, 3]))      # "[1, 2, 3]"

    # bool() - преобразование к логическому типу
    print(bool(0))             # False
    print(bool(1))             # True
    print(bool(""))            # False (пустая строка)
    print(bool("Hello"))       # True (непустая строка)
    print(bool([]))            # False (пустой список)
    print(bool([1, 2]))        # True (непустой список)
    print(bool(None))          # False

    # list() - преобразование к списку
    print(list("hello"))       # ['h', 'e', 'l', 'l', 'o']
    print(list((1, 2, 3)))     # [1, 2, 3] (из кортежа)
    print(list({1, 2, 3}))     # [1, 2, 3] (из множества)

    # tuple() - преобразование к кортежу
    print(tuple([1, 2, 3]))    # (1, 2, 3)
    print(tuple("abc"))        # ('a', 'b', 'c')

    # set() - преобразование к множеству
    print(set([1, 2, 2, 3]))   # {1, 2, 3} (дубли удаляются)
    print(set("hello"))        # {'h', 'e', 'l', 'o'}

def display_user_info(users):
    """Выводит информацию о пользователях в табличном формате."""
    print("-" * 40)
    print(f"{'Name':<15} {'Age':<5} {'Status':<10}")
    print("-" * 40)
    
    for user in users:
        status = "Active" if user['active'] else "Inactive"
        print(f"{user['name']:<15} {user['age']:<5} {status:<10}")
    
    print("-" * 40)

def test_progress():
        for i in range(1, 10):
            print(".", end="", flush=True)  # Без перевода строки
            time.sleep(0.1)
        print(" Done!")  # С переводом строки Вывод: ... Done!

def get_type_name(value):
    type_names = {
        int: "целое число",
        float: "дробное число", 
        str: "строка",
        bool: "логическое значение",
        list: "список",
        dict: "словарь",
        type(None): "пустое значение"
    }
    return type_names.get(type(value), f"неизвестный тип ({type(value)})")

total = 0

def add_to_total(value):
    # total=10
    global total
    
    total += value
    print(f"Текущий итог: {total}")
    
def create_settings_manager():
    """Создает менеджер настроек с защищенными данными."""
    settings = {
        "theme": "light",
        "language": "ru",
        "notifications": True
    }
    
    def get_setting(key):
        return settings.get(key, "Настройка не найдена")
    
    def set_setting(key, value):
        nonlocal settings
        if key in settings:
            settings[key] = value
            return True
        return False
    
    def show_all_settings():
        nonlocal settings
        for key, value in settings.items():
            print(f"{key}: {value}")
    
    return get_setting, set_setting, show_all_settings

def main():
    #test_types_conversion()
    
    # display_user_info([
    #     {"name": "Alice", "age": 25, "active": True},
    #     {"name": "Bob", "age": 30, "active": False},
    #     {"name": "Charlie", "age": 35, "active": True}
    # ])
    
    # test_progress()
    
    # print(get_type_name(42))        # целое число
    # print(get_type_name("hello"))   # строка
    # print(get_type_name([1,2,3]))   # список
    

    # add_to_total(10)  # Текущий итог: 10
    # add_to_total(20)  # Текущий итог: 30
    
    # get, set, show = create_settings_manager()

    # print(get("theme"))        # light
    # set("theme", "dark")       # True
    # show()                     # Выведет все настройки
    
    numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

    print(numbers[2:5])     # [2, 3, 4] - с 2го по 4й индекс
    print(numbers[:3])      # [0, 1, 2] - с начала до 3го индекса
    print(numbers[5:])      # [5, 6, 7, 8, 9] - с 5го до конца
    print(numbers[::2])     # [0, 2, 4, 6, 8] - каждый второй элемент
    print(numbers[::-1])    # [9, 8, 7, 6, 5, 4, 3, 2, 1, 0] - обратный порядок
    
if __name__ == "__main__":
    main()
    









