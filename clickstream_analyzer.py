"""
Clickstream Analyzer Module
Analyzes real-time clickstream data using Spark Streaming
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.types import *
from pyspark.sql.streaming import Trigger

def create_clickstream_schema():
    """
    Create schema for clickstream data
    
    Returns:
        StructType: Schema for clickstream data
    """
    clickstream_schema = StructType([
        StructField("event_id", StringType(), True),
        StructField("customer_id", StringType(), True),
        StructField("product_id", StringType(), True),
        StructField("event_type", StringType(), True),
        StructField("timestamp", StringType(), True),
        StructField("session_id", StringType(), True)
    ])
    
    return clickstream_schema

def process_clickstream_stream(spark, input_path="../data/clickstream_stream", checkpoint_path="../data/checkpoint"):
    """
    Process clickstream data stream
    
    Args:
        spark (SparkSession): Active Spark session
        input_path (str): Path to input directory for streaming data
        checkpoint_path (str): Path to checkpoint directory
        
    Returns:
        StreamingQuery: Streaming query object
    """
    # Read stream from CSV files
    clickstream_stream = spark.readStream \
        .option("header", "true") \
        .schema(create_clickstream_schema()) \
        .csv(input_path)
    
    # Convert timestamp string to timestamp type
    clickstream_with_time = clickstream_stream.withColumn(
        "event_timestamp",
        to_timestamp(col("timestamp"))
    )
    
    # Windowed aggregation - count events by type in 10-minute windows
    windowed_events = clickstream_with_time \
        .groupBy(
            window(col("event_timestamp"), "10 minutes"),
            col("event_type")
        ) \
        .count() \
        .select(
            col("window.start").alias("window_start"),
            col("window.end").alias("window_end"),
            col("event_type"),
            col("count").alias("event_count")
        )
    
    # Write stream to console for demonstration
    query = windowed_events.writeStream \
        .outputMode("complete") \
        .format("console") \
        .trigger(processingTime='10 seconds') \
        .option("truncate", False) \
        .start()
    
    return query

def analyze_user_behavior_stream(spark, input_path="../data/clickstream_stream", checkpoint_path="../data/checkpoint"):
    """
    Analyze user behavior in real-time
    
    Args:
        spark (SparkSession): Active Spark session
        input_path (str): Path to input directory for streaming data
        checkpoint_path (str): Path to checkpoint directory
        
    Returns:
        StreamingQuery: Streaming query object
    """
    # Read stream from CSV files
    clickstream_stream = spark.readStream \
        .option("header", "true") \
        .schema(create_clickstream_schema()) \
        .csv(input_path)
    
    # Convert timestamp string to timestamp type
    clickstream_with_time = clickstream_stream.withColumn(
        "event_timestamp",
        to_timestamp(col("timestamp"))
    )
    
    # Calculate session duration and activity metrics
    session_metrics = clickstream_with_time \
        .groupBy("session_id") \
        .agg(
            count("*").alias("events_count"),
            min("event_timestamp").alias("session_start"),
            max("event_timestamp").alias("session_end"),
            countDistinct("product_id").alias("products_viewed")
        ) \
        .withColumn(
            "session_duration_minutes",
            (col("session_end").cast("long") - col("session_start").cast("long")) / 60
        )
    
    # Write stream to console for demonstration
    query = session_metrics.writeStream \
        .outputMode("complete") \
        .format("console") \
        .trigger(processingTime='15 seconds') \
        .option("truncate", False) \
        .start()
    
    return query

def start_streaming_analytics():
    """
    Start streaming analytics components
    """
    from config.spark_config import create_spark_session
    
    # Create Spark session with streaming capabilities
    spark = create_spark_session("EcommerceStreamingAnalytics")
    spark.sparkContext.setLogLevel("WARN")
    
    # Create directories for streaming data if they don't exist
    import os
    os.makedirs("../data/clickstream_stream", exist_ok=True)
    os.makedirs("../data/checkpoint", exist_ok=True)
    
    print("Starting clickstream streaming analytics...")
    print("To simulate streaming data, continuously add CSV files to ../data/clickstream_stream/")
    
    # Start streaming queries
    try:
        query1 = process_clickstream_stream(spark)
        query2 = analyze_user_behavior_stream(spark)
        
        # Wait for termination
        query1.awaitTermination()
        query2.awaitTermination()
        
    except KeyboardInterrupt:
        print("Stopping streaming queries...")
        spark.stop()

# Example usage
if __name__ == "__main__":
    start_streaming_analytics()