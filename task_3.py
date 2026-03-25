import requests
import json
import os

url = "https://www.cbr-xml-daily.ru/daily_json.js"
FILE_NAME = "save.json"


def clear():
    os.system('cls' if os.name == 'nt' else 'clear')


def get_currency():
    try:
        data = requests.get(url).json()
        return data.get("Valute", {})
    except:
        print("Ошибка загрузки. Проверьте интернет.")
        return None


def show_all(curr):
    print("\nВСЕ ВАЛЮТЫ:")
    print("-" * 50)
    for code, info in curr.items():
        print(f"{code}: {info['Value']:.2f} руб. ({info['Name']})")
    print("-" * 50)
    input("Нажмите Enter")


def show_one(curr):
    code = input("Введите код валюты (USD, EUR): ").upper()
    if code in curr:
        info = curr[code]
        print(f"\n{code}: {info['Value']:.2f} руб.")
        print(f"Валюта: {info['Name']}")
    else:
        print(f"Валюта {code} не найдена")
    input("Нажмите Enter")


def load_groups():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}


def save_groups(groups):
    with open(FILE_NAME, 'w', encoding='utf-8') as f:
        json.dump(groups, f)


def show_groups(groups):
    if not groups:
        print("\nНет групп")
    else:
        print("\nГРУППЫ:")
        for name, vals in groups.items():
            print(f"{name}: {','.join(vals) if vals else 'пусто'}")
    input("\nНажмите Enter")


def create_group(groups):
    name = input("Название группы: ").strip()
    if name in groups:
        print("Такая группа уже есть")
    elif name:
        groups[name] = []
        save_groups(groups)
        print(f"Группа '{name}' создана")
    else:
        print("Название не может быть пустым")
    input("Нажмите Enter")


def edit_group(groups, curr):
    if not groups:
        print("Нет групп. Сначала создайте группу.")
        input("Нажмите Enter")
        return

    print("\nГруппы:")
    for i, name in enumerate(groups.keys(), 1):
        print(f"{i}. {name}")

    try:
        num = int(input("Выберите номер группы: ")) - 1
        names = list(groups.keys())
        if num < 0 or num >= len(names):
            print("Неверный номер")
            input("Нажмите Enter")
            return

        group_name = names[num]

        while True:
            clear()
            print(f"ГРУППА: {group_name}")
            print(f"Валюты: {','.join(groups[group_name]) if groups[group_name] else 'пусто'}")
            print("\n1 - Добавить валюту")
            print("2 - Удалить валюту")
            print("0 - Назад")

            choice = input("Выбор: ")

            if choice == "1":
                code = input("Код валюты (USD, EUR): ").upper()
                if code in curr:
                    if code not in groups[group_name]:
                        groups[group_name].append(code)
                        save_groups(groups)
                        print(f"{code} добавлена")
                    else:
                        print("Такая валюта уже есть")
                else:
                    print("Валюта не найдена")
                input("Нажмите Enter")

            elif choice == "2":
                if groups[group_name]:
                    code = input("Код валюты для удаления: ").upper()
                    if code in groups[group_name]:
                        groups[group_name].remove(code)
                        save_groups(groups)
                        print(f"{code} удалена")
                    else:
                        print("Валюты нет в группе")
                else:
                    print("В группе нет валют")
                input("Нажмите Enter")

            elif choice == "0":
                break

    except ValueError:
        print("Введите число")


def show_group_rates(groups, curr):
    if not groups:
        print("Нет групп")
        input("Нажмите Enter")
        return

    print("\nГруппы:")
    for i, name in enumerate(groups.keys(), 1):
        print(f"{i}. {name}")

    try:
        num = int(input("Выберите номер группы: ")) - 1
        names = list(groups.keys())
        if num < 0 or num >= len(names):
            print("Неверный номер")
            input("Нажмите Enter")
            return

        group_name = names[num]
        vals = groups[group_name]

        if not vals:
            print(f"Группа '{group_name}' пуста")
        else:
            print(f"\nКУРСЫ В ГРУППЕ '{group_name}':")
            print("-" * 40)
            for code in vals:
                if code in curr:
                    print(f"{code}: {curr[code]['Value']:.2f} руб.")
                else:
                    print(f"{code}: не найдена")
            print("-" * 40)
    except ValueError:
        print("Введите число")

    input("Нажмите Enter")


def main():
    print("Загрузка курсов валют")
    curr = get_currency()
    if not curr:
        return

    groups = load_groups()

    while True:
        print("=" * 40)
        print("МОНИТОРИНГ КУРСА ВАЛЮТ")
        print("=" * 40)
        print("1 - Все валюты")
        print("2 - Курс по коду")
        print("3 - Мои группы")
        print("4 - Создать группу")
        print("5 - Редактировать группу")
        print("6 - Курсы из группы")
        print("0 - Выход")
        print("=" * 40)

        choice = input("Выберите (0-6): ")

        if choice == "1":
            show_all(curr)
        elif choice == "2":
            show_one(curr)
        elif choice == "3":
            show_groups(groups)
        elif choice == "4":
            create_group(groups)
        elif choice == "5":
            edit_group(groups, curr)
        elif choice == "6":
            show_group_rates(groups, curr)
        elif choice == "0":
            print("До свидания!")
            break
        else:
            print("Ошибка! Введите 0-6")
            input("Нажмите Enter")


if __name__ == "__main__":
    main()
