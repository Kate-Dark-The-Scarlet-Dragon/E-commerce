import pytest

from src.product_category import Category


@pytest.fixture(autouse=True)
def reset_category_counters():
    """Сброс счётчиков перед каждым тестом и после него."""
    Category.reset_counters()
    yield
    Category.reset_counters()