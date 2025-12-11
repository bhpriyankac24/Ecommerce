"""
Data Processor Module
Processes and transforms e-commerce data for analytics
"""

from pyspark.sql import SparkSession, DataFrame
from pyspark.sql.functions import *
from pyspark.sql.types import *

def calculate_order_value(transactions_df, products_df):
    """
    Calculate the total value of each transaction
    
    Args:
        transactions_df (DataFrame): Transactions DataFrame
        products_df (DataFrame): Products DataFrame
        
    Returns:
        DataFrame: Transactions with order value column
    """
    # Join transactions with products to get price information
    transactions_with_price = transactions_df.join(
        products_df.select("product_id", "price"),
        on="product_id",
        how="left"
    )
    
    # Calculate order value (price * quantity - discount)
    transactions_value = transactions_with_price.withColumn(
        "order_value",
        col("price") * col("quantity") * (1 - col("discount_applied") / 100.0)
    ).drop("price")
    
    return transactions_value

def extract_date_features(df, date_column):
    """
    Extract date features from a timestamp column
    
    Args:
        df (DataFrame): Input DataFrame
        date_column (str): Name of the date column
        
    Returns:
        DataFrame: DataFrame with additional date features
    """
    # Convert string to timestamp if needed
    df_with_timestamp = df.withColumn(
        "timestamp_col",
        to_timestamp(col(date_column))
    )
    
    # Extract date features
    df_with_features = df_with_timestamp \
        .withColumn("year", year(col("timestamp_col"))) \
        .withColumn("month", month(col("timestamp_col"))) \
        .withColumn("day", dayofmonth(col("timestamp_col"))) \
        .withColumn("hour", hour(col("timestamp_col"))) \
        .withColumn("day_of_week", dayofweek(col("timestamp_col"))) \
        .withColumn("week_of_year", weekofyear(col("timestamp_col"))) \
        .drop("timestamp_col")
    
    return df_with_features

def create_customer_summary(customers_df, transactions_df):
    """
    Create customer summary statistics
    
    Args:
        customers_df (DataFrame): Customers DataFrame
        transactions_df (DataFrame): Transactions DataFrame
        
    Returns:
        DataFrame: Customer summary DataFrame
    """
    # Aggregate transaction data by customer
    customer_metrics = transactions_df.groupBy("customer_id") \
        .agg(
            count("*").alias("total_orders"),
            sum("quantity").alias("total_items_purchased"),
            sum("order_value").alias("total_spent"),
            avg("order_value").alias("avg_order_value"),
            min("transaction_date").alias("first_order_date"),
            max("transaction_date").alias("last_order_date")
        )
    
    # Join with customer data
    customer_summary = customers_df.join(
        customer_metrics,
        on="customer_id",
        how="left"
    ).fillna({
        "total_orders": 0,
        "total_items_purchased": 0,
        "total_spent": 0.0,
        "avg_order_value": 0.0
    })
    
    return customer_summary

def create_product_summary(products_df, transactions_df):
    """
    Create product summary statistics
    
    Args:
        products_df (DataFrame): Products DataFrame
        transactions_df (DataFrame): Transactions DataFrame
        
    Returns:
        DataFrame: Product summary DataFrame
    """
    # Aggregate transaction data by product
    product_metrics = transactions_df.groupBy("product_id") \
        .agg(
            sum("quantity").alias("total_quantity_sold"),
            sum("order_value").alias("total_revenue"),
            count("*").alias("number_of_orders"),
            avg("order_value").alias("avg_order_value")
        )
    
    # Join with product data
    product_summary = products_df.join(
        product_metrics,
        on="product_id",
        how="left"
    ).fillna({
        "total_quantity_sold": 0,
        "total_revenue": 0.0,
        "number_of_orders": 0,
        "avg_order_value": 0.0
    })
    
    return product_summary

def process_all_data(dataframes):
    """
    Process all e-commerce data
    
    Args:
        dataframes (dict): Dictionary of all DataFrames
        
    Returns:
        dict: Dictionary of processed DataFrames
    """
    processed_dfs = {}
    
    # Copy original DataFrames
    processed_dfs['customers'] = dataframes['customers']
    processed_dfs['products'] = dataframes['products']
    processed_dfs['clickstream'] = dataframes['clickstream']
    
    # Process transactions - calculate order value
    processed_dfs['transactions'] = calculate_order_value(
        dataframes['transactions'],
        dataframes['products']
    )
    
    # Extract date features from transactions
    processed_dfs['transactions'] = extract_date_features(
        processed_dfs['transactions'],
        "transaction_date"
    )
    
    # Extract date features from clickstream
    processed_dfs['clickstream'] = extract_date_features(
        dataframes['clickstream'],
        "timestamp"
    )
    
    # Create customer summary
    processed_dfs['customer_summary'] = create_customer_summary(
        dataframes['customers'],
        processed_dfs['transactions']
    )
    
    # Create product summary
    processed_dfs['product_summary'] = create_product_summary(
        dataframes['products'],
        processed_dfs['transactions']
    )
    
    return processed_dfs

# Example usage
if __name__ == "__main__":
    from config.spark_config import create_spark_session
    from src.ingestion.data_loader import load_all_data
    
    # Create Spark session
    spark = create_spark_session("EcommerceDataProcessorTest")
    
    # Load all data
    dataframes = load_all_data(spark)
    
    # Process all data
    processed_dfs = process_all_data(dataframes)
    
    # Show sample of processed data
    print("\nProcessed Transactions (with order value):")
    processed_dfs['transactions'].select(
        "transaction_id", "customer_id", "product_id", "quantity", "order_value"
    ).show(5)
    
    print("\nCustomer Summary:")
    processed_dfs['customer_summary'].select(
        "customer_id", "total_orders", "total_spent", "avg_order_value"
    ).show(5)
    
    print("\nProduct Summary:")
    processed_dfs['product_summary'].select(
        "product_id", "product_name", "total_quantity_sold", "total_revenue"
    ).show(5)
    
    # Stop Spark session
    spark.stop()