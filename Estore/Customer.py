from Estore import ShoppingCart, BillingInformation
from Estore.User import User


class Customer(User):
    def __init__(self, billing_information: BillingInformation, shopping_cart: ShoppingCart):
        self.__billing_information = billing_information
        self.__shopping_cart = shopping_cart
