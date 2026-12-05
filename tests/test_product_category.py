import pytest

from src.product_category import Product, Category


#=============================
#=== Тесты - Класс Product ===
#=============================

def test_create_product_and_change_price(monkeypatch):
    """Создание продукта и проверка свойства price (get/set)."""
    product = Product("Товар", "Описание", 100.0, 5)

    assert product.name == "Товар"
    assert product.description == "Описание"
    assert product.quantity == 5
    assert product.price == 100.0

    # Повышение цены
    product.price = 150.0
    assert product.price == 150.0

    # Новая цена от 0 и ниже - цена товара прежняя
    product.price = 0
    assert product.price == 150.0

    product.price = -10
    assert product.price == 150.0

    # Понижение цены - отказ пользователя
    monkeypatch.setattr("builtins.input", lambda _: "n")
    product.price = 50.0
    assert product.price == 150.0

    # Понижение цены - согласие пользователя
    monkeypatch.setattr("builtins.input", lambda _: "y")
    product.price = 50.0
    assert product.price == 50.0


def test_product_new_product_correct():
    """Корректное создание продукта из словаря."""
    product = Product.new_product(
        {"name": "Новый", "description": "Описание", "price": 10.0, "quantity": 2}
    )

    assert isinstance(product, Product)
    assert product.name == "Новый"
    assert product.description == "Описание"
    assert product.price == 10.0
    assert product.quantity == 2


def test_product_new_product_error():
    """KeyError при создании продукта из некорректного словаря."""
    with pytest.raises(KeyError):
        Product.new_product({"name": "Без полей"})


def test_create_category():
    """Создание категории: проверка счётчиков и текста продуктов."""
    p1 = Product("A", "d1", 10.0, 1)
    p2 = Product("B", "d2", 20.0, 2)

    category = Category("Категория", "Описание категории", [p1, p2])

    assert category.name == "Категория"
    assert category.description == "Описание категории"
    assert Category.category_count == 1
    assert Category.product_count == 2
    assert category.products == "A, 10.0 руб. Остаток: 1 шт.\nB, 20.0 руб. Остаток: 2 шт.\n"


def test_category_add_product():
    """Добавление продукта в существующую категорию: новый, дубликат с меньшей/большей ценой."""
    category = Category("Категория", "Описание", [])

    # Добавление нового продукта
    product = Product("A", "old", 10.0, 1)
    category.add_product(product)
    assert "A, 10.0 руб. Остаток: 1 шт." in category.products

    # Добавление дубликата продукта с меньшей ценой
    duplicate_low = Product("A", "new", 5.0, 3)
    category.add_product(duplicate_low)
    assert product.quantity == 4
    assert product.price == 10.0
    assert product.description == "old"

    # Добавление дубликата продукта с большей ценой
    duplicate_high = Product("A", "newest", 20.0, 2)
    category.add_product(duplicate_high)
    assert product.quantity == 6
    assert product.price == 20.0
    assert product.description == "newest"

    # Добавление продукта, отсутствующего в списке
    other = Product("B", "d", 30.0, 1)
    category.add_product(other)
    assert "B, 30.0 руб. Остаток: 1 шт." in category.products