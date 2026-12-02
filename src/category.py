from src.product import Product


class Category:
    """Класс представления категории продукта"""

    products: list[Product]
    name: str
    description: str
    number_categories = 0
    number_products = 0

    def __init__(self, name: str, description: str, products: list[Product]) -> None:
        """Метод для инициализации экземпляра класса. Задаем значения атрибутам экземпляра."""
        self.name = name
        self.description = description
        self.products = products

        Category.number_categories += 1
        Category.number_products += len(products)
