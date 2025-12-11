"""
Analytics Engine Module
Performs various analytics on e-commerce data
"""

from pyspark.sql import SparkSession, DataFrame
from pyspark.sql.functions import *
from pyspark.sql.types import *

def analyze_sales_trends(transactions_df):
    """
    Analyze sales trends over time
    
    Args:
        transactions_df (DataFrame): Transactions DataFrame with date features
        
    Returns:
        DataFrame: Sales trends by month
    """
    sales_trends = transactions_df.groupBy("year", "month") \
        .agg(
            count("*").alias("total_transactions"),
            sum("order_value").alias("total_revenue"),
            avg("order_value").alias("avg_order_value"),
            sum("quantity").alias("total_items_sold")
        ) \
        .orderBy("year", "month")
    
    return sales_trends

def analyze_customer_segments(customer_summary_df):
    """
    Segment customers based on spending behavior
    
    Args:
        customer_summary_df (DataFrame): Customer summary DataFrame
        
    Returns:
        DataFrame: Customer segments
    """
    # Create customer segments based on total spent
    customer_segments = customer_summary_df.withColumn(
        "segment",
        when(col("total_spent") >= 1000, "Premium")
        .when((col("total_spent") >= 500) & (col("total_spent") < 1000), "Gold")
        .when((col("total_spent") >= 100) & (col("total_spent") < 500), "Silver")
        .otherwise("Bronze")
    )
    
    # Count customers in each segment
    segment_counts = customer_segments.groupBy("segment") \
        .agg(
            count("*").alias("customer_count"),
            avg("total_spent").alias("avg_spent"),
            sum("total_spent").alias("total_spent_in_segment")
        ) \
        .orderBy(desc("total_spent_in_segment"))
    
    return segment_counts

def analyze_product_performance(product_summary_df):
    """
    Analyze product performance
    
    Args:
        product_summary_df (DataFrame): Product summary DataFrame
        
    Returns:
        DataFrame: Top performing products
    """
    # Top selling products by revenue
    top_products = product_summary_df.orderBy(desc("total_revenue")).limit(10)
    
    return top_products.select(
        "product_id", "product_name", "category", "brand",
        "total_revenue", "total_quantity_sold", "number_of_orders"
    )

def analyze_category_performance(product_summary_df):
    """
    Analyze performance by product category
    
    Args:
        product_summary_df (DataFrame): Product summary DataFrame
        
    Returns:
        DataFrame: Category performance
    """
    category_performance = product_summary_df.groupBy("category") \
        .agg(
            count("*").alias("product_count"),
            sum("total_revenue").alias("total_revenue"),
            sum("total_quantity_sold").alias("total_quantity_sold"),
            avg("total_revenue").alias("avg_revenue_per_product")
        ) \
        .orderBy(desc("total_revenue"))
    
    return category_performance

def analyze_payment_methods(transactions_df):
    """
    Analyze payment method usage
    
    Args:
        transactions_df (DataFrame): Transactions DataFrame
        
    Returns:
        DataFrame: Payment method analysis
    """
    payment_analysis = transactions_df.groupBy("payment_method") \
        .agg(
            count("*").alias("transaction_count"),
            sum("order_value").alias("total_value"),
            avg("order_value").alias("avg_transaction_value")
        ) \
        .orderBy(desc("total_value"))
    
    return payment_analysis

def generate_analytics_report(processed_dfs):
    """
    Generate a comprehensive analytics report
    
    Args:
        processed_dfs (dict): Dictionary of processed DataFrames
        
    Returns:
        dict: Dictionary of analytics results
    """
    analytics_results = {}
    
    # Sales trends analysis
    analytics_results['sales_trends'] = analyze_sales_trends(processed_dfs['transactions'])
    
    # Customer segmentation
    analytics_results['customer_segments'] = analyze_customer_segments(processed_dfs['customer_summary'])
    
    # Product performance
    analytics_results['top_products'] = analyze_product_performance(processed_dfs['product_summary'])
    
    # Category performance
    analytics_results['category_performance'] = analyze_category_performance(processed_dfs['product_summary'])
    
    # Payment method analysis
    analytics_results['payment_methods'] = analyze_payment_methods(processed_dfs['transactions'])
    
    return analytics_results

# Example usage
if __name__ == "__main__":
    from config.spark_config import create_spark_session
    from src.ingestion.data_loader import load_all_data
    from src.processing.data_processor import process_all_data
    
    # Create Spark session
    spark = create_spark_session("EcommerceAnalyticsTest")
    
    # Load and process data
    raw_dfs = load_all_data(spark)
    processed_dfs = process_all_data(raw_dfs)
    
    # Generate analytics report
    analytics_results = generate_analytics_report(processed_dfs)
    
    # Display results
    print("\n=== SALES TRENDS ===")
    analytics_results['sales_trends'].show()
    
    print("\n=== CUSTOMER SEGMENTS ===")
    analytics_results['customer_segments'].show()
    
    print("\n=== TOP PRODUCTS ===")
    analytics_results['top_products'].show()
    
    print("\n=== CATEGORY PERFORMANCE ===")
    analytics_results['category_performance'].show()
    
    print("\n=== PAYMENT METHODS ===")
    analytics_results['payment_methods'].show()
    
    # Stop Spark session
    spark.stop()