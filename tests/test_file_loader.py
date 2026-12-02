import json
from unittest.mock import mock_open, patch

import pytest

from src.file_loader import load_categories_from_json
from src.product_category import Category, Product


def test_load_categories_from_json_valid():
    """Загрузка корректных данных."""
    data = [
        {
            "name": "Электроника",
            "description": "Техника",
            "products": [
                {"name": "Ноутбук", "description": "Игровой", "price": "75000.90", "quantity": "3"},
                {"name": "Мышь", "description": "Беспроводная", "price": 945, "quantity": 10}
            ]
        }
    ]

    json_text = json.dumps(data, ensure_ascii=False)

    with patch("builtins.open", mock_open(read_data=json_text)):
        categories = load_categories_from_json("dummy.json")

    assert len(categories) == 1

    category = categories[0]

    assert isinstance(category, Category)
    assert category.name == "Электроника"
    assert category.description == "Техника"
    assert len(category.products) == 2
    assert all(isinstance(p, Product) for p in category.products)

    assert category.products[0].name == "Ноутбук"
    assert category.products[0].description == "Игровой"
    assert category.products[0].price == 75000.90
    assert category.products[0].quantity == 3

    assert category.products[1].name == "Мышь"
    assert category.products[1].description == "Беспроводная"
    assert category.products[1].price == 945
    assert category.products[1].quantity == 10


@pytest.mark.parametrize(
    "side_effect, read_data",
    [
        (FileNotFoundError, None),        # Файл отсутствует
        (None, "{invalid json"),          # Файл повреждён
        (None, '{"name": "not a list"}'), # В корне — объект
        (None, '"string"')                # В корне — строка
    ]
)
def test_load_categories_from_json_returns_empty_on_invalid_file(side_effect, read_data):
    """Загрузка некорректных файлов с разным результатом - ошибка или возврат пустого списка."""
    if side_effect is not None:
        patcher = patch("builtins.open", side_effect=side_effect)
    else:
        patcher = patch("builtins.open", mock_open(read_data=read_data))

    with patcher:
        assert load_categories_from_json("dummy.json") == []


def test_load_categories_from_json_skips_invalid_categories_and_products():
    """Загрузка части файла, исключая некорретные данные."""
    data = [
        "не словарь",
        {
            "name": "Нет списка продуктов",
            "description": "products не является списком",
            "products": {}
        },
        {
            "name": "Нет описания",
            "products": []
        },
        {
            "name": "Корректная категория",
            "description": "ok",
            "products": [
                "не словарь",
                {"name": "Нет цены", "description": "x", "quantity": 1},
                {"name": "Некорректная цена", "description": "x", "price": "abc", "quantity": 1},
                {"name": "Некорректное количество", "description": "x", "price": 1, "quantity": "abc"},
                {"name": "Корректный продукт", "description": "x", "price": "10.5", "quantity": "2"}
            ]
        }
    ]

    json_text = json.dumps(data, ensure_ascii=False)

    with patch("builtins.open", mock_open(read_data=json_text)):
        categories = load_categories_from_json("dummy.json")

    assert len(categories) == 1
    assert categories[0].name == "Корректная категория"
    assert len(categories[0].products) == 1
    assert categories[0].products[0].name == "Корректный продукт"
    assert categories[0].products[0].price == 10.5
    assert categories[0].products[0].quantity == 2
