import streamlit as st
import pandas as pd
from db import get_orders
from models.order import Order
from utils import format_date, format_money

@st.dialog('Order Details')
def show_order_modal(order):
    st.write('**Order ID:**', order.id)
    st.write('**Order Date:**', order.date)

    st.divider()

    st.write('**Customer:**', order.customer_name)
    st.write('**Email:**', order.customer_email)
    
    st.divider()

    st.write('**Total Quantity:**', order.total_quantity)
    st.write('**Products:**')
    st.dataframe(order.products, hide_index=True)

    st.divider()

    col_left, col_right = st.columns([3, 2])
    with col_right:
        st.write('**Total Amount:**', f'{order.total_amount}')

def rename_columns(df):
    return df.rename(columns={
        'order_id': 'Order ID',
        'order_date': 'Order Date',
        'customer_name': 'Customer',
        'total_amount': 'Total Amount'
    })

def on_select_order():
    selected_index = st.session_state.get('order', {}).get('selection', {}).get('rows', [])
    if selected_index:
        index = selected_index[0]
        row = st.session_state['orders'].iloc[index]
        
        order = Order(row)
        order.set_order()
        show_order_modal(order)

def orders_view():
    st.header('Orders')

    if 'orders' not in st.session_state:
        with st.spinner('Loading orders...'):
            orders = get_orders()
            orders = rename_columns(orders)
            orders['Order Date'] = orders['Order Date'].apply(format_date)
            orders['Total Amount'] = orders['Total Amount'].apply(format_money)

            st.session_state['orders'] = orders
    
    st.dataframe(
        st.session_state.get('orders', pd.DataFrame()),
        hide_index=True,
        key='order',
        selection_mode='single-row',
        on_select=on_select_order
    )