from src.category import Category
from src.product import Product


def test_product_init(category: Category, product2: Product, product1: Product) -> None:
    assert product1.name == "Samsung Galaxy S23 Ultra"
    assert product1.description == "256GB, Серый цвет, 200MP камера"
    assert product1.price == 170000.0
    assert product1.quantity == 4
    assert product2.name == "Iphone 15"
    assert product2.description == "512GB, Gray space"
    assert product2.price == 200000.0
    assert product2.quantity == 7
