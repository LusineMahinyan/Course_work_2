from abc import ABC, abstractmethod
from typing import List

from src.vacancies.vacancy import Vacancy


class BaseFileConnector(ABC):
    @abstractmethod
    def add_vacancy(self, vacancy: Vacancy) -> None:
        pass

    @abstractmethod
    def get_vacancy(self, **criteria) -> List[Vacancy]:
        pass

    @abstractmethod
    def delete_vacancy(self, vacancy: Vacancy) -> None:
        pass
