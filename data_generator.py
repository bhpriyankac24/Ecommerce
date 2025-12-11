"""
Sample E-commerce Data Generator
Generates synthetic e-commerce data for demonstration purposes
"""

import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import os

def generate_customers(n_customers=1000):
    """Generate sample customer data"""
    customers = []
    for i in range(n_customers):
        customer = {
            'customer_id': f'CUST_{i:05d}',
            'age': random.randint(18, 80),
            'gender': random.choice(['M', 'F']),
            'location': random.choice(['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix', 
                                     'Philadelphia', 'San Antonio', 'San Diego', 'Dallas', 'San Jose']),
            'signup_date': (datetime.now() - timedelta(days=random.randint(30, 1000))).strftime('%Y-%m-%d')
        }
        customers.append(customer)
    return pd.DataFrame(customers)

def generate_products(n_products=500):
    """Generate sample product data"""
    categories = ['Electronics', 'Clothing', 'Books', 'Home & Kitchen', 'Sports', 'Beauty', 'Toys', 'Automotive']
    brands = ['BrandA', 'BrandB', 'BrandC', 'BrandD', 'BrandE']
    
    products = []
    for i in range(n_products):
        product = {
            'product_id': f'PROD_{i:05d}',
            'product_name': f'Product {i}',
            'category': random.choice(categories),
            'brand': random.choice(brands),
            'price': round(random.uniform(5.0, 1000.0), 2),
            'rating': round(random.uniform(1.0, 5.0), 1)
        }
        products.append(product)
    return pd.DataFrame(products)

def generate_transactions(customers_df, products_df, n_transactions=10000):
    """Generate sample transaction data"""
    transactions = []
    
    customer_ids = customers_df['customer_id'].tolist()
    product_ids = products_df['product_id'].tolist()
    
    for i in range(n_transactions):
        transaction = {
            'transaction_id': f'TRAN_{i:07d}',
            'customer_id': random.choice(customer_ids),
            'product_id': random.choice(product_ids),
            'quantity': random.randint(1, 10),
            'transaction_date': (datetime.now() - timedelta(days=random.randint(0, 365))).strftime('%Y-%m-%d %H:%M:%S'),
            'payment_method': random.choice(['Credit Card', 'Debit Card', 'PayPal', 'Cash']),
            'discount_applied': random.choice([0, 5, 10, 15, 20])
        }
        transactions.append(transaction)
    return pd.DataFrame(transactions)

def generate_clickstream_data(customers_df, products_df, n_events=50000):
    """Generate sample clickstream data"""
    events = ['view', 'add_to_cart', 'remove_from_cart', 'purchase']
    event_weights = [0.6, 0.25, 0.05, 0.1]  # Probabilities for each event
    
    clickstream = []
    
    customer_ids = customers_df['customer_id'].tolist()
    product_ids = products_df['product_id'].tolist()
    
    for i in range(n_events):
        event = {
            'event_id': f'EVENT_{i:08d}',
            'customer_id': random.choice(customer_ids),
            'product_id': random.choice(product_ids),
            'event_type': random.choices(events, weights=event_weights)[0],
            'timestamp': (datetime.now() - timedelta(minutes=random.randint(0, 525600))).strftime('%Y-%m-%d %H:%M:%S'),  # Up to 1 year ago
            'session_id': f'SESSION_{random.randint(1, 10000):06d}'
        }
        clickstream.append(event)
    return pd.DataFrame(clickstream)

def save_dataframes_to_csv(data_dir='../data'):
    """Generate all data and save to CSV files"""
    # Create data directory if it doesn't exist
    os.makedirs(data_dir, exist_ok=True)
    
    # Generate data
    print("Generating customer data...")
    customers_df = generate_customers(1000)
    customers_df.to_csv(f'{data_dir}/customers.csv', index=False)
    
    print("Generating product data...")
    products_df = generate_products(500)
    products_df.to_csv(f'{data_dir}/products.csv', index=False)
    
    print("Generating transaction data...")
    transactions_df = generate_transactions(customers_df, products_df, 10000)
    transactions_df.to_csv(f'{data_dir}/transactions.csv', index=False)
    
    print("Generating clickstream data...")
    clickstream_df = generate_clickstream_data(customers_df, products_df, 50000)
    clickstream_df.to_csv(f'{data_dir}/clickstream.csv', index=False)
    
    print(f"All data saved to {data_dir} directory")
    return customers_df, products_df, transactions_df, clickstream_df

if __name__ == "__main__":
    # Generate sample data
    customers_df, products_df, transactions_df, clickstream_df = save_dataframes_to_csv()
    
    # Display sample of each dataset
    print("\nCustomers sample:")
    print(customers_df.head())
    
    print("\nProducts sample:")
    print(products_df.head())
    
    print("\nTransactions sample:")
    print(transactions_df.head())
    
    print("\nClickstream sample:")
    print(clickstream_df.head())