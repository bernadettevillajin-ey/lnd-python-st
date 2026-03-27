import streamlit as st
from PIL import Image
from tabs.orders import orders_view
from tabs.reports import reports_view

st.set_page_config(
    page_title='Eilish Fragrances',
    page_icon=(Image.open('logo.png')),
    layout='wide'
)

tab1, tab2 = st.tabs(['Orders', 'Reports'])

with tab1:
    orders_view()
with tab2:
    reports_view()