"""Reguli simple pentru extragerea cantității, unității și ingredientului."""

import re
from fractions import Fraction


def normalize_ingredient_text(text):
    """Uniformizează literele, fracțiile și spațiile din text."""
    fraction_symbols = {
        "¼": "1/4",
        "½": "1/2",
        "¾": "3/4",
        "⅓": "1/3",
        "⅔": "2/3",
        "⅛": "1/8",
        "⅜": "3/8",
        "⅝": "5/8",
        "⅞": "7/8",
    }

    text = text.lower()

    for symbol, fraction in fraction_symbols.items():
        # Separăm numărul întreg de fracție: 1½ devine 1 1/2.
        text = re.sub(r"(\d)" + symbol, r"\1 " + fraction, text)
        text = text.replace(symbol, fraction)

    text = text.replace("⁄", "/")
    text = re.sub(r"\s+", " ", text).strip()

    return text


# Căutăm formele complexe înaintea numerelor simple.
quantity_pattern = re.compile(
    r"^(?P<quantity>"
    r"\d+\s+\d+/\d+"
    r"|\d+/\d+"
    r"|\d+(?:\.\d+)?"
    r")(?=\s|$)"
)


def extract_quantity(text):
    """Extrage cantitatea de la începutul textului."""
    normalized_text = normalize_ingredient_text(text)
    match = quantity_pattern.match(normalized_text)

    if match is None:
        return None

    quantity_text = match.group("quantity")

    try:
        # Pentru 1 1/4, adunăm partea întreagă cu fracția.
        return sum(float(Fraction(part)) for part in quantity_text.split())
    except (ValueError, ZeroDivisionError):
        return None


unit_aliases = {
    "g": "gram",
    "gram": "gram",
    "grams": "gram",
    "kg": "kilogram",
    "kilogram": "kilogram",
    "kilograms": "kilogram",
    "ml": "milliliter",
    "milliliter": "milliliter",
    "milliliters": "milliliter",
    "l": "liter",
    "liter": "liter",
    "liters": "liter",
    "cup": "cup",
    "cups": "cup",
    "tsp": "teaspoon",
    "teaspoon": "teaspoon",
    "teaspoons": "teaspoon",
    "tbsp": "tablespoon",
    "tablespoon": "tablespoon",
    "tablespoons": "tablespoon",
    "oz": "ounce",
    "ounce": "ounce",
    "ounces": "ounce",
    "lb": "pound",
    "lbs": "pound",
    "pound": "pound",
    "pounds": "pound",
    "pinch": "pinch",
    "pinches": "pinch",
    "clove": "clove",
    "cloves": "clove",
    "sprig": "sprig",
    "sprigs": "sprig",
    "can": "can",
    "cans": "can",
    "package": "package",
    "packages": "package",
}


def extract_unit(text):
    """Caută o unitate cunoscută imediat după cantitate."""
    normalized_text = normalize_ingredient_text(text)
    quantity_match = quantity_pattern.match(normalized_text)

    if quantity_match is None or extract_quantity(text) is None:
        return None

    remaining_text = normalized_text[quantity_match.end():].strip()
    unit_match = re.match(r"^([a-z]+)\.?(?=\s|$)", remaining_text)

    if unit_match is None:
        return None

    return unit_aliases.get(unit_match.group(1))


def extract_ingredient(text):
    """Extrage o primă variantă a numelui folosind reguli simple."""
    remaining_text = normalize_ingredient_text(text)
    quantity_match = quantity_pattern.match(remaining_text)

    if quantity_match is not None and extract_quantity(text) is not None:
        remaining_text = remaining_text[quantity_match.end():].strip()

        # Eliminăm unitatea doar dacă este recunoscută.
        if extract_unit(text) is not None:
            unit_match = re.match(
                r"^([a-z]+)\.?(?=\s|$)",
                remaining_text,
            )
            remaining_text = remaining_text[unit_match.end():].strip()

    # Detaliile de preparare sunt adesea după prima virgulă.
    remaining_text = remaining_text.split(",", maxsplit=1)[0]
    remaining_text = re.sub(r"\bto taste\s*$", "", remaining_text)
    remaining_text = remaining_text.strip(" .;:")

    return remaining_text or None


def parse_ingredient(text):
    """Reunește rezultatele celor trei funcții de extracție."""
    return {
        "ingredient_text": text,
        "quantity": extract_quantity(text),
        "unit": extract_unit(text),
        "ingredient": extract_ingredient(text),
    }
