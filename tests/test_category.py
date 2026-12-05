from src.category import Category
from src.product import Product


def test_category_init(category: Category, product2: Product, product1: Product) -> None:
    Category.number_products = 0
    assert category.name == "Смартфоны"
    assert category.description == "Смартфоны, как коммуникации"
    assert product1 in category.products
    assert product2 in category.products


def test_category_product_count(category: Category) -> None:
    assert Category.number_products == len(category.products)
