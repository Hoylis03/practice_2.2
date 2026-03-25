import psutil
import os


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def show_menu():
    print("=" * 50)
    print("СИСТЕМНЫЙ МОНИТОР")
    print("=" * 50)
    print("1 - ПОКАЗАТЬ ИНФОРМАЦИЮ СИСТЕМЫ")
    print("0 - ВЫХОД")
    print("=" * 50)


def show_stats():
    print("\n" + "=" * 50)
    print("ТЕКУЩЕЕ СОСТОЯНИЕ СИСТЕМЫ")
    print("=" * 50)

    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage('/')

    print(f"\n[ЗАГРУЗКА ПРОЦЕССОРА]")
    print(f"CPU: {cpu}%")
    if cpu < 30:
        print("Статус: Нормальная нагрузка")
    elif cpu < 70:
        print("Статус: Средняя нагрузка")
    else:
        print("Статус: Высокая нагрузка!")

    print(f"\n[ОПЕРАТИВНАЯ ПАМЯТЬ]")
    print(f"Загрузка: {memory.percent}%")
    print(f"Всего: {round(memory.total / (1024 ** 3), 1)} ГБ")
    print(f"Используется: {round(memory.used / (1024 ** 3), 1)} ГБ")
    print(f"Свободно: {round(memory.free / (1024 ** 3), 1)} ГБ")

    if memory.percent < 50:
        print("Статус: Нормально")
    elif memory.percent < 80:
        print("Статус: Средняя нагрузка")
    else:
        print("Статус: Высокая нагрузка!")

    print(f"\n[ЗАГРУЗКА ДИСКА]")
    print(f"Загрузка: {disk.percent}%")
    print(f"Всего: {round(disk.total / (1024 ** 3), 1)} ГБ")
    print(f"Занято: {round(disk.used / (1024 ** 3), 1)} ГБ")
    print(f"Свободно: {round(disk.free / (1024 ** 3), 1)} ГБ")

    if disk.percent < 70:
        print("Статус: Нормально")
    elif disk.percent < 90:
        print("Статус: Стоит очистить диск")
    else:
        print("Статус: Критически мало места!")

    print("\n" + "=" * 50)


def main():
    try:
        import psutil
    except ImportError:
        print("=" * 50)
        print("ОШИБКА: библиотека psutil не установлена!")
        print("=" * 50)
        print("\nДля установки выполните команду:")
        print("pip install psutil")
        print("\nИли для Python 3:")
        print("pip3 install psutil")
        return

    while True:
        clear_screen()
        show_menu()

        choice = input("Выберите действие (0-1): ")

        if choice == "1":
            clear_screen()
            show_stats()
            input("\nНажмите Enter для продолжения!")

        elif choice == "0":
            clear_screen()
            print("=" * 50)
            print("Программа завершена. До свидания!")
            print("=" * 50)
            break

        else:
            print("\nОШИБКА! Введите 0 или 1")
            input("Нажмите Enter для продолжения!")


if __name__ == "__main__":
    main()