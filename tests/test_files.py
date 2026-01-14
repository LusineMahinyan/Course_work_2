import os

import pytest

from src.files.json_saver import JSONSaver
from src.vacancies.vacancy import Vacancy

TEST_FILE = "tests/test_vacancies.json"


@pytest.fixture
def cleanup_file():
    yield
    if os.path.exists(TEST_FILE):
        os.remove(TEST_FILE)


def test_add_get_delete(cleanup_file):
    saver = JSONSaver(TEST_FILE)
    v = Vacancy("Dev", "url1", 50000, "desc")

    saver.add_vacancy(v)
    data = saver.get_vacancy(title="Dev")
    assert len(data) == 1
    assert data[0].salary == 50000

    saver.delete_vacancy(v)
    data = saver.get_vacancy(title="Dev")
    assert len(data) == 0
