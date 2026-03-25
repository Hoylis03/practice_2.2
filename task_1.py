import requests

urls = [
    "https://github.com/",
    "https://www.binance.com/en",
    "https://tomtit.tomsk.ru/",
    "https://jsonplaceholder.typicode.com/",
    "https://moodle.tomtit-tomsk.ru/"
]


def get_status_description(status_code):
    if status_code == 200:
        return "доступен"
    elif status_code == 403:
        return "вход запрещен"
    elif status_code == 404:
        return "не найден"
    elif 500 <= status_code < 600:
        return "ошибка сервера"
    else:
        return "неизвестный статус"


def main():
    print("=" * 60)
    print("Утилита проверки доступности веб-сайтов")
    print("Выполняется проверка следующих адресов:")
    for url in urls:
        print(f"{url}")
    print("=" * 60)
    print()

    for url in urls:
        try:
            response = requests.get(url)

            status_code = response.status_code

            status_text = get_status_description(status_code)

            print(f"{url} – {status_text} – {status_code}")

        except requests.exceptions.ConnectionError:
            print(f"{url} – не доступен – ошибка соединения")

        except requests.exceptions.RequestException:
            print(f"{url} – не доступен – ошибка при выполнении запроса")

        except Exception as e:
            print(f"{url} – не доступен – непредвиденная ошибка: {e}")

    print()
    print("=" * 60)
    print("Проверка завершена!")


if __name__ == "__main__":
    main()