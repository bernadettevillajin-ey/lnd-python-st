from db import get_order
from utils import format_money
from models.products import Products

class Order:
    def __init__(self, order):
        self.id = order.get('Order ID')
        self.date = order.get('Order Date')
        self.customer_name = order.get('Customer')
        self.total_amount = order.get('Total Amount')
        self.customer_email = None
        self.products = []
        self.total_quantity = 0

    def _set_email(self, order_df):
        if 'customer_email' in order_df.columns:
            self.customer_email = order_df['customer_email'].iloc[0]

    def _set_products(self, order_df):
        products = Products(order_df)
        self.products = products.get_products()
        self.total_quantity = products.get_total_quantity()
    
    def set_order(self):
        try:
            order_df = get_order(self.id)
            self._set_email(order_df)
            self._set_products(order_df)
        except Exception as e:
            print(f'Error getting order details for order {self.id}:', e)
            return None