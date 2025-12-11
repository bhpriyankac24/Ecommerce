"""
Dashboard Module
Creates visualizations for e-commerce analytics using Plotly and Dash
"""

import dash
from dash import dcc, html, Input, Output
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from pyspark.sql import SparkSession
import os

def convert_spark_df_to_pandas(spark_df):
    """
    Convert Spark DataFrame to Pandas DataFrame
    
    Args:
        spark_df (DataFrame): Spark DataFrame
        
    Returns:
        DataFrame: Pandas DataFrame
    """
    return spark_df.toPandas()

def create_sales_trend_chart(sales_trends_df):
    """
    Create sales trend visualization
    
    Args:
        sales_trends_df (DataFrame): Sales trends data
        
    Returns:
        Figure: Plotly figure
    """
    # Convert to pandas for plotting
    sales_pd = convert_spark_df_to_pandas(sales_trends_df)
    
    # Create the figure
    fig = go.Figure()
    
    # Add revenue line
    fig.add_trace(go.Scatter(
        x=sales_pd['year'].astype(str) + '-' + sales_pd['month'].astype(str),
        y=sales_pd['total_revenue'],
        mode='lines+markers',
        name='Total Revenue'
    ))
    
    # Update layout
    fig.update_layout(
        title='Monthly Sales Trends',
        xaxis_title='Month',
        yaxis_title='Revenue ($)',
        hovermode='x unified'
    )
    
    return fig

def create_customer_segment_chart(customer_segments_df):
    """
    Create customer segment visualization
    
    Args:
        customer_segments_df (DataFrame): Customer segments data
        
    Returns:
        Figure: Plotly figure
    """
    # Convert to pandas for plotting
    segments_pd = convert_spark_df_to_pandas(customer_segments_df)
    
    # Create pie chart
    fig = px.pie(
        segments_pd,
        values='customer_count',
        names='segment',
        title='Customer Segments Distribution'
    )
    
    return fig

def create_top_products_chart(top_products_df):
    """
    Create top products visualization
    
    Args:
        top_products_df (DataFrame): Top products data
        
    Returns:
        Figure: Plotly figure
    """
    # Convert to pandas for plotting
    products_pd = convert_spark_df_to_pandas(top_products_df)
    
    # Create bar chart
    fig = px.bar(
        products_pd,
        x='product_name',
        y='total_revenue',
        title='Top 10 Products by Revenue',
        labels={'total_revenue': 'Revenue ($)', 'product_name': 'Product'}
    )
    
    fig.update_layout(xaxis_tickangle=-45)
    
    return fig

def create_category_performance_chart(category_performance_df):
    """
    Create category performance visualization
    
    Args:
        category_performance_df (DataFrame): Category performance data
        
    Returns:
        Figure: Plotly figure
    """
    # Convert to pandas for plotting
    category_pd = convert_spark_df_to_pandas(category_performance_df)
    
    # Create bar chart
    fig = px.bar(
        category_pd,
        x='category',
        y='total_revenue',
        title='Category Performance by Revenue',
        labels={'total_revenue': 'Revenue ($)', 'category': 'Category'}
    )
    
    return fig

def create_dashboard_app(analytics_results):
    """
    Create Dash dashboard application
    
    Args:
        analytics_results (dict): Dictionary of analytics results
        
    Returns:
        Dash: Dash application
    """
    # Initialize Dash app
    app = dash.Dash(__name__)
    
    # Create figures
    sales_fig = create_sales_trend_chart(analytics_results['sales_trends'])
    segment_fig = create_customer_segment_chart(analytics_results['customer_segments'])
    products_fig = create_top_products_chart(analytics_results['top_products'])
    category_fig = create_category_performance_chart(analytics_results['category_performance'])
    
    # Define app layout
    app.layout = html.Div([
        html.H1("E-Commerce Analytics Dashboard", style={'text-align': 'center'}),
        
        html.Div([
            dcc.Graph(figure=sales_fig)
        ], style={'width': '100%', 'display': 'inline-block'}),
        
        html.Div([
            html.Div([
                dcc.Graph(figure=segment_fig)
            ], style={'width': '50%', 'display': 'inline-block'}),
            
            html.Div([
                dcc.Graph(figure=category_fig)
            ], style={'width': '50%', 'display': 'inline-block'})
        ]),
        
        html.Div([
            dcc.Graph(figure=products_fig)
        ], style={'width': '100%', 'display': 'inline-block'})
    ])
    
    return app

def start_dashboard(analytics_results):
    """
    Start the dashboard application
    
    Args:
        analytics_results (dict): Dictionary of analytics results
    """
    app = create_dashboard_app(analytics_results)
    
    # Run the app
    print("Starting dashboard on http://127.0.0.1:8050/")
    app.run_server(debug=True, host='127.0.0.1', port=8050)

# Example usage
if __name__ == "__main__":
    from config.spark_config import create_spark_session
    from src.ingestion.data_loader import load_all_data
    from src.processing.data_processor import process_all_data
    from src.analytics.analytics_engine import generate_analytics_report
    
    # Create Spark session
    spark = create_spark_session("EcommerceDashboardTest")
    
    # Load and process data
    raw_dfs = load_all_data(spark)
    processed_dfs = process_all_data(raw_dfs)
    
    # Generate analytics report
    analytics_results = generate_analytics_report(processed_dfs)
    
    # Start dashboard
    start_dashboard(analytics_results)
    
    # Stop Spark session
    spark.stop()