import requests
import os


def clear():
    os.system('cls' if os.name == 'nt' else 'clear')


def get_user(username):
    url = f"https://api.github.com/users/{username}"
    r = requests.get(url)

    if r.status_code == 404:
        print("Пользователь не найден")
        return None
    if r.status_code != 200:
        print("Ошибка загрузки")
        return None

    return r.json()


def get_repos(username):
    url = f"https://api.github.com/users/{username}/repos"
    r = requests.get(url)

    if r.status_code != 200:
        return None
    return r.json()


def search_repos(query):
    url = f"https://api.github.com/search/repositories?q={query}"
    r = requests.get(url)

    if r.status_code != 200:
        return None
    return r.json()


def main():
    while True:
        print("=" * 40)
        print("GITHUB API")
        print("=" * 40)
        print("1 - Профиль пользователя")
        print("2 - Репозитории пользователя")
        print("3 - Поиск репозиториев")
        print("0 - Выход")
        print("=" * 40)

        choice = input("Выберите (0-3): ")

        if choice == "1":
            name = input("Имя пользователя: ")
            user = get_user(name)
            if user:
                print("\n" + "=" * 40)
                print("ПРОФИЛЬ")
                print("=" * 40)
                print(f"Имя: {user.get('name', '-')}")
                print(f"Логин: {user['login']}")
                print(f"Ссылка: {user['html_url']}")
                print(f"Репозиториев: {user['public_repos']}")
                print(f"Подписчиков: {user['followers']}")
                print("=" * 40)
            input("\nНажмите Enter")

        elif choice == "2":
            name = input("Имя пользователя: ")
            repos = get_repos(name)
            if repos:
                print("\n" + "=" * 40)
                print("РЕПОЗИТОРИИ")
                print("=" * 40)
                for repo in repos:
                    print(f"\nНазвание: {repo['name']}")
                    print(f"Ссылка: {repo['html_url']}")
                    print(f"Язык: {repo['language'] or 'Не указан'}")
                    print("-" * 30)
            else:
                print("Пользователь не найден!")
            input("\nНажмите Enter")

        elif choice == "3":
            query = input("Поиск: ")
            data = search_repos(query)
            if data:
                print(f"\nНайдено: {data['total_count']}")
                print("-" * 40)
                for repo in data['items'][:10]:
                    print(f"\n{repo['name']}")
                    print(f"Автор: {repo['owner']['login']}")
                    print(f"Ссылка: {repo['html_url']}")
                    print(f"Язык: {repo['language'] or 'Не указан'}")
                    print(f"Звезд: {repo['stargazers_count']}")
            input("\nНажмите Enter")

        elif choice == "0":
            print("До свидания!")
            break

        else:
            print("Ошибка! Введите 0-3")
            input("Нажмите Enter")


if __name__ == "__main__":
    main()