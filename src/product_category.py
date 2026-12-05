from typing import Any


class Product:
    """Класс для представления продукта.

    Attributes:
        __price: Цена продукта.
        name: Название продукта.
        description: Описание продукта.
        quantity: Количество продуктов.
    """

    __price: float

    name: str
    description: str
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
        self.quantity = quantity
        self.__price = price

    @property
    def price(self) -> float:
        """
        Получение цены продукта.
        :return: Цена продукта.
        """
        return self.__price

    @price.setter
    def price(self, new_price: float) -> None:
        """
        Изменение цены продукта.
        :param new_price: Новая цена продукта.
        Если новая цена будет ниже "0", то остаётся старая цена.
        Если новая цена ниже старой - в консоли будет задан вопрос о согласии на смену цены.
        """
        if new_price <= 0:
            print("Цена не должна быть нулевая или отрицательная")
            return

        if new_price < self.__price:
            answer = input("Новая цена продукта ниже текущей цены. Вы согласны? (y/n): ").strip()

            if answer.lower() != "y":
                return

        self.__price = new_price

    @classmethod
    def new_product(cls, params: dict[str, Any]) -> "Product":
        try:
            name = params["name"]
            description = params["description"]
            price = params["price"]
            quantity = params["quantity"]

            return Product(name, description, price, quantity)
        except KeyError as e:
            print(f"Ошибка при попытке создать продукт: {e}")

            raise e


class Category:
    """Класс для представления категории продуктов.

    Attributes:
        __products: Список продуктов данной категории.
        name: Наименование категории продуктов.
        description: Описание категории продуктов.
        category_count: Общее количество категорий.
        product_count: Общее количество продуктов из всех категорий.
    """

    __products: list[Product]

    name: str
    description: str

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
        self.__products = products
        Category.category_count += 1
        Category.product_count += len(products)

    def add_product(self, new_product: Product) -> None:
        """
        Добавить новый продукт в список продуктов категории.
        :param new_product: Добавляемый продукт.
        Если новый продукт есть в списке продуктов категории, то:
        1. К количеству существующего продукта добавляется количество из "нового" продукта;
        2. Если новая цена больше старой, то у существующего продукта обновляется цена и описание.
        """
        existing_product = next(
            (product for product in self.__products if getattr(product, "name", None) == new_product.name), None
        )

        if existing_product:
            existing_product.quantity += new_product.quantity

            if new_product.price > existing_product.price:
                existing_product.price = new_product.price
                existing_product.description = new_product.description
        else:
            self.__products.append(new_product)

    @property
    def products(self) -> str:
        products_str: str = ""

        for product in self.__products:
            products_str += f"{product.name}, {product.price} руб. Остаток: {product.quantity} шт.\n"

        return products_str

    @classmethod
    def reset_counters(cls) -> None:
        """Сброс счётчиков категорий и продуктов (для тестов)."""
        cls.category_count = 0
        cls.product_count = 0
