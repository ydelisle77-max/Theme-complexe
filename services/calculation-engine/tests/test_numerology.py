from datetime import date

from sol_engine.numerology import calculate, normalize_name, reduce_number


def test_normalizes_diacritics_and_punctuation():
    assert normalize_name("Éléonore d'Ångers") == "ELEONOREDANGERS"


def test_master_numbers_are_preserved_but_44_is_reduced():
    assert reduce_number(11) == (11, [11])
    assert reduce_number(44) == (8, [44, 8])


def test_calculation_is_auditable():
    result = calculate("John Smith", date(1990, 1, 1), 2026)
    assert result["life_path"] == {"value": 3, "reductions": [21, 3]}
    assert result["normalized_name"] == "JOHNSMITH"
    assert result["personal_year"]["year"] == 2026
