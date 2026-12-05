# Проект "Ядро динтернет-магазина"

## Содержание
- [Описание](#описание)
- [Статус проекта](#статус-проекта)
- [Реализация](#реализация)
- [Установка](#установка)
- [Команда проекта](#команда-проекта)

## Описание
Данный проект создаётся в рамках обучения курса "Python-разработчик" онлайн-университета цифровых профессий SkyPro.
Это приложение будет представлять ядро для интернет-магазина.

### Статус проекта:
В данный момент проект находится в статусе разработки.

### Реализация
Реализованы следующие модули:
- Модуль [**`file_loader.py`**](docs/api/file_loader.md):
  - [🔧 load_categories_from_json](docs/api/file_loader.md#load_categories_from_json) - Загрузка списка категорий из JSON-файла;
- Модуль [**`logger_setup.py`**](docs/api/logger_setup.md):
  - [🔧 setup_logger](docs/api/logger_setup.md#setup_logger) - Создание и настройка логгера для указанного модуля;
- Модуль [**`product_category.py`**](docs/api/product_category.md):
  - [📦 Product](docs/api/product_category.md#Product) -  Класс для представления продукта:
    - [⚙️ Product.price](docs/api/product_category.md#Product.price) - Получение цены продукта;
    - [⚙️ Product.price](docs/api/product_category.md#Product.price) - Изменение цены продукта;
  - [📦 Category](docs/api/product_category.md#Category) - Класс для представления категории продуктов:
    - [⚙️ Category.add_product](docs/api/product_category.md#Category.add_product) - Добавить новый продукт в список продуктов категории;
    - [⚙️ Category.reset_counters](docs/api/product_category.md#Category.reset_counters) - Сброс счётчиков категорий и продуктов (для тестов).

> 📘 **Полная документация** с примерами и описанием параметров доступна в папке [`docs/api`](docs/api).

### Тестирование

Для запуска тестов в консоли введите команду:
```
pytest tests
```
## Установка:

1. Клонирование репозитория:
```
https://github.com/Kate-Dark-The-Scarlet-Dragon/E-commerce.git
```
2. Установка Poetry:
```
pip install poetry
```
3. Установка зависимостей через Poetry:
```
poetry install
```

### 📊 Результаты покрытия тестами

```
📈 Покрытие кода:    Кол-во       Процент
                     тестов      покрытия
src\__init__.py           0          100%
src\file_loader.py       46          100%
src\logger_setup.py      27          100%
src\product_category.py  65          100%
TOTAL                   138          100%
```

> 📊 **HTML отчёт покрытия**: [`htmlcov/index.html`](htmlcov/src/index.html)

## Команда проекта

- [Соловкина Екатерина](tg://resolve?domain=the_scarlet_dragon) - Back-End Engineer
~~~~