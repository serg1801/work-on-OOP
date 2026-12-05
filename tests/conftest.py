import pytest

from src.category import Category
from src.product import Product


@pytest.fixture
def product1() -> Product:
    return Product(
        name="Samsung Galaxy S23 Ultra", description="256GB, Серый цвет, 200MP камера", price=170000.0, quantity=4
    )


@pytest.fixture
def product2() -> Product:
    return Product(name="Iphone 15", description="512GB, Gray space", price=200000.0, quantity=7)


@pytest.fixture
def category(product1: Product, product2: Product) -> Category:
    return Category(name="Смартфоны", description="Смартфоны, как коммуникации", products=[product1, product2])
