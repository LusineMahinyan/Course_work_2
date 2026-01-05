from typing import Any

import requests

from src.api.base_api import BaseAPI


class HeadHunterAPI(BaseAPI):
    """
    Класс для работы с API платформы hh.ru.
    Реализует методы подключения и получения вакансий.
    """

    def __init__(self) -> None:
        self.__base_url: str = "https://api.hh.ru/vacancies"

    def _connect(self) -> None:
        response = requests.get(self.__base_url)
        if response.status_code != 200:
            raise ConnectionError(f"Ошибка подключения к API hh.ru. Статус: {response.status_code}")

    def get_vacancy(self, keyword: str) -> list[dict[str, Any]]:
        """Точно реализует абстрактный метод"""
        self._connect()
        params = {"text": keyword, "area": 113, "per_page": 20}
        response = requests.get(self.__base_url, params=params)
        response.raise_for_status()
        data: dict[str, Any] = response.json()
        return data.get("items", [])
