import os
from dotenv import load_dotenv
import pyodbc
import pandas as pd

load_dotenv()

server = os.getenv('AZURE_SQL_SERVER')
database = os.getenv('AZURE_SQL_DATABASE')
username = os.getenv('AZURE_SQL_USERNAME')
password = os.getenv('AZURE_SQL_PASSWORD')
driver = '{ODBC Driver 18 for SQL Server}'

connection_string = f'''
    DRIVER={driver};
    SERVER={server};
    DATABASE={database};
    UID={username};
    PWD={password};
    Encrypt=yes;
    TrustServerCertificate=no;
    Connection Timeout=30;
'''

def _get_connection():
    try:
        conn = pyodbc.connect(connection_string)
        return conn
    except Exception as e:
        print('Error connecting to Azure SQL Database:', e)
        return None

def _execute_query(query):
    conn = _get_connection()
    if conn is None:
        return pd.DataFrame()
    
    try:
        df = pd.read_sql(query, conn)
        print('Query executed successfully:', query)
        return df
    except Exception as e:
        print('Error executing query:', e)
        return pd.DataFrame()
    finally:
        conn.close()

def get_orders():
    return _execute_query('SELECT * FROM vm_orders ORDER BY [Order Date] DESC')

def get_order(order_id):
    return _execute_query(f'''
        SELECT
            customer_email,
            product_name,
            ml,
            quantity,
            unit_price
        FROM vm_orders_products
        WHERE order_id = {order_id}
    ''')

def get_orders_products():
    return _execute_query('SELECT * FROM vm_orders_products')