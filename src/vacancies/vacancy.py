from typing import Optional


class Vacancy:
    """
    Класс для представления вакансии.
    Поддерживает сравнение вакансий по зарплате.
    """

    __slots__ = ("__title", "__url", "__salary", "__description")

    def __init__(
        self,
        title: str,
        url: str,
        salary: Optional[int],
        description: str,
    ) -> None:
        self.__title = title
        self.__url = url
        self.__salary = self.__validate_salary(salary)
        self.__description = description

    @staticmethod
    def __validate_salary(salary: Optional[int]) -> int:
        """
        Валидирует значение зарплаты.
        Если зарплата не указана, возвращает 0.
        """
        if salary is None or salary < 0:
            return 0
        return salary

    @property
    def salary(self) -> int:
        """Возвращает зарплату вакансии."""
        return self.__salary

    def __lt__(self, other: "Vacancy") -> bool:
        """Меньше по зарплате."""
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.salary < other.salary

    def __gt__(self, other: "Vacancy") -> bool:
        """Больше по зарплате."""
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.salary > other.salary

    def to_dict(self) -> dict:
        """
        Преобразует вакансию в словарь для сохранения в файл.
        """
        return {
            "title": self.__title,
            "url": self.__url,
            "salary": self.__salary,
            "description": self.__description,
        }
