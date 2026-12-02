class Product:
    """Класс для представления продукта.

    Attributes:
        name: Название продукта.
        description: Описание продукта.
        price: Цена продукта.
        quantity: Количество продуктов.
    """
    name: str
    description: str
    price: float
    quantity: int

    def __init__(self, name: str, description: str, price: float, quantity: int) -> None:
        """
        Инициализация продукта.
        :param name: Название продукта.
        :param description: Описание продукта.
        :param price: Цена продукта.
        :param quantity: Количество продуктов.
        """
        self.name = name
        self.description = description
        self.price = price
        self.quantity = quantity


class Category:
    """Класс для представления категории продуктов.

    Attributes:
        name: Наименование категории продуктов.
        description: Описание категории продуктов.
        products: Список продуктов данной категории.
        category_count: Общее количество категорий.
        product_count: Общее количество продуктов из всех категорий.
    """

    name: str
    description: str
    products: list[Product]

    category_count = 0
    product_count = 0

    def __init__(self, name: str, description: str, products: list[Product]) -> None:
        """
        Инициализация категории продуктов.
        :param name: Наименование категории продуктов.
        :param description: Описание категории продуктов.
        :param products: Список продуктов данной категории.
        """
        self.name = name
        self.description = description
        self.products = products
        Category.category_count += 1
        Category.product_count += len(products)


    @classmethod
    def reset_counters(cls) -> None:
        """Сброс счётчиков категорий и продуктов (для тестов)."""
        cls.category_count = 0
        cls.product_count = 0