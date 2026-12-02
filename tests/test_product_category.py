import pytest

from src.product_category import Product, Category


@pytest.fixture
def product_list():
    return [
        Product("Телефон", "Смартфон", 50000.0, 10),
        Product("Ноутбук", "Игровой", 120000.0, 5),
        Product("Наушники", "Беспроводные", 3000.0, 25)
    ]

#=============================
#=== Тесты - Класс Product ===
#=============================

def test_create_product():
    """Создание продукта."""
    product = Product("Телевизор", "LG", 70000.0, 12)

    assert product.name == "Телевизор"
    assert product.description == "LG"
    assert product.price == 70000.0
    assert product.quantity == 12


#==============================
#=== Тесты - Класс Category ===
#==============================

def test_create_categories(product_list):
    """Создание категорий."""
    category_1 = Category("Электроника", "Техника", product_list)

    assert category_1.name == "Электроника"
    assert category_1.description == "Техника"
    assert category_1.products == product_list
    assert category_1.category_count == 1
    assert category_1.product_count == 3

    category_2 = Category("Мобильные устройства", "Средства связи", [product_list[0]])

    assert category_2.name == "Мобильные устройства"
    assert category_2.description == "Средства связи"
    assert category_2.products == [product_list[0]]
    assert category_2.category_count == 2
    assert category_2.product_count == 4