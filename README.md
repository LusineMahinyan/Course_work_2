# Курсовая работа: Интеграция с API hh.ru

## О проекте
Программа получает вакансии с платформы [hh.ru](https://hh.ru), сохраняет их в JSON-файл и предоставляет удобный интерфейс для:

- Фильтрации по ключевым словам
- Сортировки по зарплате
- Вывода топ N вакансий

Проект выполнен в рамках курса Python-разработки SlyPro.

---

## Структура проекта

   ```bash
project_folder 
│
├── src/
│   ├── __init__.py
│   ├── api/
│   │   ├── __init__.py
│   │   └── hh_api.py           # Логика работы с hh.ru API
│   ├── files/
│   │   ├── __init__.py
│   │   └── json_saver.py       # Работа с JSON
│   └── vacancies/
│       ├── __init__.py
│       └── vacancy.py          # Класс Vacancy
│
├── tests/
│   ├── __init__.py
│   ├── test_api.py             # Тесты API
│   ├── test_files.py           # Тесты JSONSaver
│   └── test_vacancy.py         # Тесты Vacancy
│
├── data/
│   └── vacancies.json          # Файл с сохранёнными вакансиями
│
├── main.py                     # Интерфейс пользователя
├── requirements.txt            # Зависимости проекта (pip)
├── pyproject.toml              # Конфиг проекта (mypy, black, flake8)
├── user_settings.json          # Настройки (если понадобятся)
└── README.md                   # Документация
``` 

## Установка зависимостей

```bash
pip install -r requirements.