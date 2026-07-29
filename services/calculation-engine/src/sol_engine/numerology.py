"""Pure Pythagorean numerology calculations with auditable steps."""

import unicodedata
from datetime import date

MASTER_NUMBERS = {11, 22, 33}
VOWELS = frozenset("AEIOUY")


def normalize_name(value: str) -> str:
    """Return unaccented uppercase A-Z letters from a birth name."""
    decomposed = unicodedata.normalize("NFKD", value.upper())
    return "".join(char for char in decomposed if "A" <= char <= "Z")


def reduce_number(value: int) -> tuple[int, list[int]]:
    """Reduce a positive integer while preserving 11, 22 and 33."""
    steps = [value]
    while value > 9 and value not in MASTER_NUMBERS:
        value = sum(int(digit) for digit in str(value))
        steps.append(value)
    return value, steps


def letter_value(char: str) -> int:
    return (ord(char) - ord("A")) % 9 + 1


def _name_number(letters: str) -> dict:
    values = [letter_value(char) for char in letters]
    value, reductions = reduce_number(sum(values))
    return {"value": value, "letters": letters, "letter_values": values, "reductions": reductions}


def calculate(full_birth_name: str, birth_date: date, target_year: int) -> dict:
    """Calculate all MVP numerology values without generating interpretation."""
    letters = normalize_name(full_birth_name)
    vowels = "".join(char for char in letters if char in VOWELS)
    consonants = "".join(char for char in letters if char not in VOWELS)
    life_total = sum(int(digit) for digit in birth_date.strftime("%Y%m%d"))
    life_value, life_steps = reduce_number(life_total)
    personal_total = birth_date.day + birth_date.month + sum(int(d) for d in str(target_year))
    personal_value, personal_steps = reduce_number(personal_total)
    return {
        "normalized_name": letters,
        "life_path": {"value": life_value, "reductions": life_steps},
        "expression": _name_number(letters),
        "soul_urge": _name_number(vowels),
        "personality": _name_number(consonants),
        "personal_year": {"year": target_year, "value": personal_value, "reductions": personal_steps},
    }
