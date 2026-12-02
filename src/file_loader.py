import json

from src.logger_setup import setup_logger
from src.product_category import Category, Product

# Настройка логгера
logger = setup_logger(__name__)


def load_categories_from_json(file_path: str) -> list[Category]:
    """
    Загрузка списка категорий из JSON-файла.
    :param file_path: Путь к JSON-файлу.
    :return: Список категорий.
    Если файл не найден, пустой, повреждён, не может быть прочитан или содержит не список категорий,
    то возвращается пустой список.
    """
    logger.info(f"Запуск загрузки категорий из файла: {file_path}")

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
    except (OSError, PermissionError, FileNotFoundError, json.JSONDecodeError) as e:
        # Файл не может быть прочитан, не найден или повреждён
        logger.error(f"Ошибка при загрузке категорий: {e}")

        return []

    if not isinstance(data, list):
        logger.error("Корневой элемент JSON должен быть списком категорий.")

        return []

    categories: list[Category] = []

    for category_index, category_data in enumerate(data):
        if not isinstance(category_data, dict):
            logger.error(f"Категория с индексом {category_index} должна быть объектом (словарём).")
            continue

        try:
            category_name: str = category_data["name"]
            category_description: str = category_data["description"]
            products_data = category_data["products"]
        except KeyError as e:
            logger.error(f"В категории с индексом {category_index} отсутствует ключ {e}.")
            continue

        if not isinstance(products_data, list):
            logger.error(f"Поле 'products' категории '{category_name}' должно быть списком.")
            continue

        products: list[Product] = []

        for product_index, product_data in enumerate(products_data):
            if not isinstance(product_data, dict):
                logger.error(
                    f"Продукт с индексом {product_index} в категории "
                    f"'{category_name}' должен быть объектом (словарём)."
                )
                continue

            try:
                product = Product(
                    name=product_data["name"],
                    description=product_data["description"],
                    price=float(product_data["price"]),
                    quantity=int(product_data["quantity"]),
                )
            except KeyError as e:
                logger.error(
                    f"В продукте с индексом {product_index} категории " f"'{category_name}' отсутствует ключ {e}."
                )
                continue
            except (TypeError, ValueError) as e:
                logger.error(
                    f"Некорректные типы данных в продукте с индексом "
                    f"{product_index} категории '{category_name}': {e}"
                )
                continue

            products.append(product)

        categories.append(Category(name=category_name, description=category_description, products=products))

    return categories
