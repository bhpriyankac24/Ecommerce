# E-Commerce Analytics with Apache Spark

This project demonstrates how to use Apache Spark for e-commerce analytics, including data processing, real-time streaming, machine learning for recommendations, and visualization.

## Project Structure

- `data/` - Sample e-commerce data
- `src/` - Source code
  - `ingestion/` - Data ingestion modules
  - `processing/` - Data processing and transformation
  - `analytics/` - Analytics and reporting
  - `ml/` - Machine learning models
  - `streaming/` - Real-time streaming components
  - `visualization/` - Dashboard and visualization
- `requirements.txt` - Python dependencies
- `config/` - Configuration files
- `main.py` - Main application entry point
- `demo_notebook.ipynb` - Jupyter notebook demonstration
- `run_pipeline.py` - Complete pipeline runner

## Features

1. Batch processing of e-commerce data
2. Real-time user activity tracking
3. Customer segmentation and product recommendations
4. Sales trend analysis
5. Interactive dashboard for business insights

## Prerequisites

- Python 3.7+
- Apache Spark 3.0+
- Required Python packages (see requirements.txt)

## Installation

1. Clone or download this repository
2. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Quick Start

Run the complete pipeline with one command:
```bash
python run_pipeline.py
```

### Manual Steps

1. Generate sample data:
   ```bash
   python main.py --generate-data
   ```

2. Run batch processing:
   ```bash
   python main.py --batch-process
   ```

3. Start the dashboard:
   ```bash
   python main.py --dashboard
   ```
   Then open http://127.0.0.1:8050/ in your browser

4. Run streaming simulation (in a separate terminal):
   ```bash
   python src/streaming/simulate_streaming.py
   ```

### Jupyter Notebook

You can also run the demo notebook:
```bash
jupyter notebook demo_notebook.ipynb
```

## Modules

- **Data Generation**: Creates synthetic e-commerce data including customers, products, transactions, and clickstream data
- **Data Ingestion**: Loads CSV data into Spark DataFrames
- **Data Processing**: Transforms and enriches data with calculated metrics
- **Analytics Engine**: Performs various analyses including sales trends, customer segmentation, and product performance
- **Machine Learning**: Builds a recommendation system using collaborative filtering
- **Streaming Analytics**: Processes real-time clickstream data
- **Visualization**: Creates interactive dashboards for data exploration

## Architecture

This project follows a modular architecture:

1. **Ingestion Layer**: Loads data from various sources
2. **Processing Layer**: Transforms and enriches data
3. **Analytics Layer**: Performs calculations and aggregations
4. **ML Layer**: Applies machine learning algorithms
5. **Streaming Layer**: Handles real-time data processing
6. **Visualization Layer**: Presents results through dashboards

The system can process both batch and streaming data, making it suitable for real-time analytics.