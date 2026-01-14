import json
from pathlib import Path
from typing import List

from src.files.file_connector import BaseFileConnector
from src.vacancies.vacancy import Vacancy


class JSONSaver(BaseFileConnector):
    """Класс для работы с JSON-файлом"""

    def __init__(self, filename: str = "data/vacancies.json") -> None:
        self.__filename = filename
        file_path = Path(self.__filename)
        if not file_path.exists():
            file_path.write_text(json.dumps([]), encoding="utf-8")

    def add_vacancy(self, vacancy: Vacancy) -> None:
        """
            Добавляет вакансию в JSON-файл, если такой вакансии ещё нет.

            :param vacancy: Объект вакансии
            """
        data = self._load_data()
        if not any(v["url"] == vacancy.to_dict()["url"] for v in data):
            data.append(vacancy.to_dict())
            self._save_data(data)

    def get_vacancy(self, **criteria) -> List[Vacancy]:
        """Реализация абстрактного метода"""
        data = self._load_data()
        result = []
        for v in data:
            match = True
            for key, value in criteria.items():
                if v.get(key) != value:
                    match = False
                    break
            if match:
                result.append(
                    Vacancy(title=v["title"], url=v["url"], salary=v["salary"], description=v["description"])
                )
        return result

    def delete_vacancy(self, vacancy: Vacancy) -> None:
        data = self._load_data()
        data = [v for v in data if v["url"] != vacancy.to_dict()["url"]]
        self._save_data(data)

    def _load_data(self) -> List[dict]:
        """Загружает данные из JSON-файла."""
        with open(self.__filename, "r", encoding="utf-8") as f:
            return json.load(f)

    def _save_data(self, data: List[dict]) -> None:
        # используем write_text, чтобы IDE не ругалось на SupportsWrite[str]
        Path(self.__filename).write_text(json.dumps(data, indent=4, ensure_ascii=False), encoding="utf-8")
