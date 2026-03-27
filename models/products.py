from utils import format_money

class Products:
    def __init__(self, df):
        self.df_products = df.copy()
        self._set_products()
    
    def _drop_email(self):
        if 'customer_email' in self.df_products.columns:
            self.df_products.drop(columns=['customer_email'], inplace=True)

    def _add_subtotal(self):
        if {'quantity', 'unit_price'}.issubset(self.df_products.columns):
            self.df_products['subtotal'] = self.df_products['quantity'] * self.df_products['unit_price']
    
    def _format_money(self):
        for col in ['unit_price', 'subtotal']:
            if col in self.df_products:
                self.df_products[col] = self.df_products[col].apply(format_money)
    
    def _rename_columns(self):
        self.df_products.rename(columns={
            'product_name': 'Product Name',
            'ml': 'Size (ml)',
            'quantity': 'Quantity',
            'unit_price': 'Unit Price',
            'subtotal': 'Sub Total'
        }, inplace=True)
    
    def _set_products(self):
        self._drop_email()
        self._add_subtotal()
        self._format_money()
        self._rename_columns()
    
    def get_products(self):
        return self.df_products
    
    def get_total_quantity(self):
        if 'Quantity' in self.df_products.columns:
            return self.df_products['Quantity'].sum()
        return 0