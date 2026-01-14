from abc import ABC, abstractmethod
from typing import List

from src.vacancies.vacancy import Vacancy


class BaseFileConnector(ABC):
    """
    Абстрактный класс для работы с хранилищем вакансий.
    Определяет интерфейс для добавления, получения и удаления вакансий
    независимо от типа хранилища (JSON, CSV, БД и т.д.).
    """

    @abstractmethod
    def add_vacancy(self, vacancy: Vacancy) -> None:
        """
        Добавляет вакансию в хранилище.
        """
        pass

    @abstractmethod
    def get_vacancy(self, **criteria) -> List[Vacancy]:
        """
        Получает вакансии из хранилища по заданным критериям.
        :param criteria: Параметры фильтрации вакансий
        :return: список вакансий
        """
        pass

    @abstractmethod
    def delete_vacancy(self, vacancy: Vacancy) -> None:
        """
        Удаляет вакансию из хранилища.
        """
        pass
