from abc import ABC, abstractmethod
from typing import Any, List


class BaseAPI(ABC):
    """
    Абстрактный класс для работы с API сервисов вакансий.
    Определяет общий интерфейс для подключения к API и получения вакансий.
    """

    @abstractmethod
    def _connect(self) -> None:
        """
        Приватный метод для подключения к API.
        Должен выполнять проверку доступности сервиса.
        """
        pass

    @abstractmethod
    def get_vacancy(self, keyword: str) -> List[dict[str, Any]]:
        """
        Получает список вакансий по ключевому слову.
        :param keyword: Ключевое слово для поиска
        :return: Список вакансий в виде списка словарей
        """
        pass
