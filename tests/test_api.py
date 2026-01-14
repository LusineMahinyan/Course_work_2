from src.api.hh_api import HeadHunterAPI


def test_get_vacancies():
    api = HeadHunterAPI()
    results = api.get_vacancy("Python")
    # Если список не пустой, проверяем наличие ключей
    if results:
        v = results[0]
        assert "name" in v
        assert "alternate_url" in v
