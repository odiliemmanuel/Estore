from Estore.ProductCategory import ProductCategory


class Product:

    def __init__(self, product_id: int, product_name: str, product_price: float, product_description: str, category: ProductCategory):
        self._product_id = product_id
        self._product_name = product_name
        self._product_price = product_price
        self._product_description = product_description
        self._category = category
