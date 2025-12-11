"""
Data Loader Module
Loads e-commerce data into Spark DataFrames
"""

from pyspark.sql import SparkSession
from pyspark.sql.types import *
import os

def load_customer_data(spark, file_path="../data/customers.csv"):
    """
    Load customer data into a Spark DataFrame
    
    Args:
        spark (SparkSession): Active Spark session
        file_path (str): Path to the customers CSV file
        
    Returns:
        DataFrame: Spark DataFrame with customer data
    """
    # Define schema for customer data
    customer_schema = StructType([
        StructField("customer_id", StringType(), True),
        StructField("age", IntegerType(), True),
        StructField("gender", StringType(), True),
        StructField("location", StringType(), True),
        StructField("signup_date", StringType(), True)
    ])
    
    # Load data with schema
    customer_df = spark.read.csv(file_path, header=True, schema=customer_schema)
    return customer_df

def load_product_data(spark, file_path="../data/products.csv"):
    """
    Load product data into a Spark DataFrame
    
    Args:
        spark (SparkSession): Active Spark session
        file_path (str): Path to the products CSV file
        
    Returns:
        DataFrame: Spark DataFrame with product data
    """
    # Define schema for product data
    product_schema = StructType([
        StructField("product_id", StringType(), True),
        StructField("product_name", StringType(), True),
        StructField("category", StringType(), True),
        StructField("brand", StringType(), True),
        StructField("price", DoubleType(), True),
        StructField("rating", DoubleType(), True)
    ])
    
    # Load data with schema
    product_df = spark.read.csv(file_path, header=True, schema=product_schema)
    return product_df

def load_transaction_data(spark, file_path="../data/transactions.csv"):
    """
    Load transaction data into a Spark DataFrame
    
    Args:
        spark (SparkSession): Active Spark session
        file_path (str): Path to the transactions CSV file
        
    Returns:
        DataFrame: Spark DataFrame with transaction data
    """
    # Define schema for transaction data
    transaction_schema = StructType([
        StructField("transaction_id", StringType(), True),
        StructField("customer_id", StringType(), True),
        StructField("product_id", StringType(), True),
        StructField("quantity", IntegerType(), True),
        StructField("transaction_date", StringType(), True),
        StructField("payment_method", StringType(), True),
        StructField("discount_applied", IntegerType(), True)
    ])
    
    # Load data with schema
    transaction_df = spark.read.csv(file_path, header=True, schema=transaction_schema)
    return transaction_df

def load_clickstream_data(spark, file_path="../data/clickstream.csv"):
    """
    Load clickstream data into a Spark DataFrame
    
    Args:
        spark (SparkSession): Active Spark session
        file_path (str): Path to the clickstream CSV file
        
    Returns:
        DataFrame: Spark DataFrame with clickstream data
    """
    # Define schema for clickstream data
    clickstream_schema = StructType([
        StructField("event_id", StringType(), True),
        StructField("customer_id", StringType(), True),
        StructField("product_id", StringType(), True),
        StructField("event_type", StringType(), True),
        StructField("timestamp", StringType(), True),
        StructField("session_id", StringType(), True)
    ])
    
    # Load data with schema
    clickstream_df = spark.read.csv(file_path, header=True, schema=clickstream_schema)
    return clickstream_df

def load_all_data(spark, data_dir="../data"):
    """
    Load all e-commerce data into Spark DataFrames
    
    Args:
        spark (SparkSession): Active Spark session
        data_dir (str): Path to the data directory
        
    Returns:
        dict: Dictionary containing all DataFrames
    """
    dataframes = {}
    
    # Load all data files
    dataframes['customers'] = load_customer_data(spark, f"{data_dir}/customers.csv")
    dataframes['products'] = load_product_data(spark, f"{data_dir}/products.csv")
    dataframes['transactions'] = load_transaction_data(spark, f"{data_dir}/transactions.csv")
    dataframes['clickstream'] = load_clickstream_data(spark, f"{data_dir}/clickstream.csv")
    
    return dataframes

# Example usage
if __name__ == "__main__":
    from config.spark_config import create_spark_session
    
    # Create Spark session
    spark = create_spark_session("EcommerceDataLoaderTest")
    
    # Load all data
    dataframes = load_all_data(spark)
    
    # Show sample of each dataset
    for name, df in dataframes.items():
        print(f"\n{name.capitalize()} DataFrame:")
        df.show(5)
        print(f"Count: {df.count()}")
    
    # Stop Spark session
    spark.stop()