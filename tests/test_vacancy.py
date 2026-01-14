from src.vacancies.vacancy import Vacancy


def test_salary_validation():
    v1 = Vacancy("Dev", "url1", None, "desc")
    assert v1.salary == 0

    v2 = Vacancy("Dev", "url2", -100, "desc")
    assert v2.salary == 0

    v3 = Vacancy("Dev", "url3", 50000, "desc")
    assert v3.salary == 50000


def test_comparison():
    v1 = Vacancy("Dev", "url1", 50000, "desc")
    v2 = Vacancy("Dev", "url2", 70000, "desc")
    assert v1 < v2
    assert v2 > v1


def test_to_dict():
    v = Vacancy("Dev", "url1", 60000, "desc")
    d = v.to_dict()
    assert d["title"] == "Dev"
    assert d["salary"] == 60000
    assert d["description"] == "desc"
