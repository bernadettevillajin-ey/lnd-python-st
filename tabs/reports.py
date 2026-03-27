import streamlit as st
from db import get_orders_products

def reports_view():
    st.header('Reports')

    with st.spinner('Loading order data...'):
        orders_df = get_orders_products()

    # -------------------------
    # FILTERS (INLINE)
    # -------------------------
    col1, col2 = st.columns(2)

    with col1:
        min_date = orders_df['order_created_at'].min().date()
        max_date = orders_df['order_created_at'].max().date()
        date_range = st.date_input('Date Range', [min_date, max_date])

    with col2:
        products = st.multiselect(
            'Select Product',
            orders_df['product_name'].unique()
        )

    # Apply filters
    orders_df_filtered = orders_df.copy()

    if len(date_range) == 2:
        orders_df_filtered = orders_df_filtered[
            (orders_df_filtered['order_created_at'].dt.date >= date_range[0]) &
            (orders_df_filtered['order_created_at'].dt.date <= date_range[1])
        ]

    if products:
        orders_df_filtered = orders_df_filtered[
            orders_df_filtered['product_name'].isin(products)
        ]

    # -------------------------
    # KPIs
    # -------------------------
    total_revenue = orders_df_filtered['product_total'].sum()
    total_orders = orders_df_filtered['order_id'].nunique()
    total_customers = orders_df_filtered['customer_id'].nunique()

    order_totals = orders_df_filtered.groupby('order_id')['product_total'].sum()
    avg_order_value = order_totals.mean() if not order_totals.empty else 0

    k1, k2, k3, k4 = st.columns(4)

    k1.metric('Revenue', f'{(total_revenue or 0):,.2f}')
    k2.metric('Orders', total_orders)
    k3.metric('Customers', total_customers)
    k4.metric('Avg Order Value', f'{(avg_order_value or 0):,.2f}')

    st.divider()

    col1_1, col1_2 = st.columns(2)

    with col1_1:
        # -------------------------
        # SALES OVER TIME
        # -------------------------
        st.subheader('Sales Over Time')

        sales_over_time = (
            orders_df_filtered.groupby(orders_df_filtered['order_created_at'].dt.date)
            .agg(revenue=('product_total', 'sum'))
        )

        if sales_over_time.empty:
            st.info('No sales data for the selected filters.')
        else:
            st.dataframe(sales_over_time)
            st.line_chart(sales_over_time)
    
    with col1_2:
        # -------------------------
        # TOP PRODUCTS
        # -------------------------
        st.subheader('Top Products')

        product_report = (
            orders_df_filtered.groupby('product_name')
            .agg(
                revenue=('product_total', 'sum'),
                quantity=('quantity', 'sum'),
                orders=('order_id', 'nunique')
            )
            .sort_values(by='revenue', ascending=False)
        )

        if product_report.empty:
            st.info('No product data for the selected filters.')
        else:
            st.dataframe(product_report)
            st.bar_chart(product_report, horizontal=True)

    col2_1, col2_2 = st.columns(2)

    with col2_1:
        # -------------------------
        # SIZE ANALYSIS
        # -------------------------
        st.subheader('Size (ml) Analysis')

        size_report = (
            orders_df_filtered.groupby('ml')
            .agg(
                revenue=('product_total', 'sum'),
                quantity=('quantity', 'sum')
            )
            .sort_values(by='revenue', ascending=False)
        )

        if size_report.empty:
            st.info('No size data for the selected filters.')
        else:
            st.dataframe(size_report)
            st.bar_chart(size_report['revenue'])

    with col2_2:
        # -------------------------
        # TOP CUSTOMERS
        # -------------------------
        st.subheader('Top Customers')

        customer_report = (
            orders_df_filtered.groupby(['customer_id', 'customer_name'])
            .agg(
                revenue=('product_total', 'sum'),
                orders=('order_id', 'nunique'),
                items=('quantity', 'sum')
            )
            .sort_values(by='revenue', ascending=False)
            .head(10)
        )

        if customer_report.empty:
            st.info('No customer data for the selected filters.')
        else:
            st.dataframe(customer_report)

    # -------------------------
    # RAW DATA
    # -------------------------
    st.subheader('Raw Data')
    if orders_df_filtered.empty:
        st.info('No data to display for the selected filters.')
    else:
        st.dataframe(orders_df_filtered)