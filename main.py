from src.api.hh_api import HeadHunterAPI
from src.files.json_saver import JSONSaver
from src.vacancies.vacancy import Vacancy


def user_interaction() -> None:
    """
    Функция взаимодействия с пользователем через консоль.
    Позволяет искать и фильтровать вакансии.
    """
    hh_api = HeadHunterAPI()
    json_saver = JSONSaver()

    # Ввод поискового запроса
    search_query = input("Введите поисковый запрос: ").strip()
    if not search_query:
        print("Пустой запрос, выходим.")
        return

    # Получаем вакансии с hh.ru
    vacancies_data = hh_api.get_vacancy(search_query)
    vacancies_list = []

    for v in vacancies_data:
        # Проверяем, есть ли salary
        salary_data = v.get("salary")
        salary_from = 0
        if salary_data and salary_data.get("from"):
            salary_from = salary_data["from"]

        vac = Vacancy(
            title=v.get("name", "No title"),
            url=v.get("alternate_url", ""),
            salary=salary_from,
            description=v.get("snippet", {}).get("requirement", "")
        )
        vacancies_list.append(vac)

        # Сохраняем вакансию в JSON
        json_saver.add_vacancy(vac)

    # Ввод фильтров
    try:
        top_n = int(input("Сколько вакансий вывести в топ N по зарплате? "))
    except ValueError:
        top_n = 5

    keywords = input("Введите ключевые слова для фильтрации вакансий (через пробел): ").split()

    # Фильтрация
    filtered = [
        vac_obj for vac_obj in vacancies_list
        if all(k.lower() in (vac_obj.to_dict()['description'] or "").lower() for k in keywords)
    ]

    # Сортировка по зарплате
    sorted_vacancies = sorted(filtered, key=lambda vac_obj: vac_obj.salary, reverse=True)

    # Вывод топ N
    print(f"\nТоп {top_n} вакансий по зарплате:")
    for vac_obj in sorted_vacancies[:top_n]:
        print(f"{vac_obj.to_dict()['title']} | {vac_obj.salary} | {vac_obj.to_dict()['url']}")

if __name__ == "__main__":
    user_interaction()
