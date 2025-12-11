"""
Main Application
Entry point for the e-commerce analytics system with Apache Spark
"""

import argparse
import os
from config.spark_config import create_spark_session, stop_spark_session
from src.ingestion.data_generator import save_dataframes_to_csv
from src.ingestion.data_loader import load_all_data
from src.processing.data_processor import process_all_data
from src.analytics.analytics_engine import generate_analytics_report
from src.ml.recommender import build_recommendation_system
from src.visualization.dashboard import start_dashboard

def generate_sample_data():
    """Generate sample e-commerce data"""
    print("Generating sample e-commerce data...")
    save_dataframes_to_csv()
    print("Sample data generation complete!")

def run_batch_processing():
    """Run batch processing pipeline"""
    print("Starting batch processing pipeline...")
    
    # Create Spark session
    spark = create_spark_session("EcommerceBatchProcessing")
    
    try:
        # Load data
        print("Loading data...")
        raw_dataframes = load_all_data(spark)
        
        # Process data
        print("Processing data...")
        processed_dataframes = process_all_data(raw_dataframes)
        
        # Generate analytics report
        print("Generating analytics report...")
        analytics_results = generate_analytics_report(processed_dataframes)
        
        # Build recommendation system
        print("Building recommendation system...")
        model, recommendations = build_recommendation_system(processed_dataframes)
        
        # Show sample results
        print("\n=== SAMPLE ANALYTICS RESULTS ===")
        print("Sales Trends:")
        analytics_results['sales_trends'].show(5)
        
        print("\nCustomer Segments:")
        analytics_results['customer_segments'].show()
        
        print("\nTop Products:")
        analytics_results['top_products'].show(5)
        
        print("\nSample Recommendations:")
        recommendations.show(10)
        
        # Save results
        print("Saving results...")
        recommendations.coalesce(1).write.mode("overwrite").csv("../data/recommendations", header=True)
        print("Results saved to ../data/recommendations")
        
        return analytics_results, recommendations
        
    finally:
        # Stop Spark session
        stop_spark_session(spark)
        print("Batch processing complete!")

def start_interactive_dashboard(analytics_results):
    """Start interactive dashboard"""
    print("Starting interactive dashboard...")
    print("Access the dashboard at: http://127.0.0.1:8050/")
    start_dashboard(analytics_results)

def main():
    """Main function"""
    parser = argparse.ArgumentParser(description="E-Commerce Analytics with Apache Spark")
    parser.add_argument("--generate-data", action="store_true", help="Generate sample e-commerce data")
    parser.add_argument("--batch-process", action="store_true", help="Run batch processing pipeline")
    parser.add_argument("--dashboard", action="store_true", help="Start interactive dashboard")
    
    args = parser.parse_args()
    
    # Create required directories
    os.makedirs("../data", exist_ok=True)
    
    # Execute based on arguments
    if args.generate_data:
        generate_sample_data()
    
    if args.batch_process:
        analytics_results, recommendations = run_batch_processing()
    
    if args.dashboard:
        # If we haven't run batch processing, we need to load the data
        if not args.batch_process:
            spark = create_spark_session("EcommerceDashboard")
            try:
                raw_dataframes = load_all_data(spark)
                processed_dataframes = process_all_data(raw_dataframes)
                analytics_results = generate_analytics_report(processed_dataframes)
            finally:
                stop_spark_session(spark)
        
        start_interactive_dashboard(analytics_results)

if __name__ == "__main__":
    main()