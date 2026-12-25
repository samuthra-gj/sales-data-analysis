# Sales Data Analysis Using Python

## Project overview
This project analyzes a sample retail sales dataset using Python, Pandas, NumPy and Matplotlib. It demonstrates data cleaning, monthly sales trends, top-selling products and city-wise sales.

> **Dataset note:** `data/sales_data.csv` is a generated sample dataset for academic demonstration. It is not confidential company data or a verified real-world business export. It intentionally contains a few missing values so the cleaning workflow can be demonstrated.

## Objectives
- Load and inspect sales data from CSV.
- Handle missing values and duplicate orders.
- Calculate monthly revenue.
- Identify top-selling products by revenue.
- Compare sales across cities.
- Export cleaned data and charts.

## Tools
- Python
- Pandas
- NumPy
- Matplotlib
- Google Colab / Jupyter Notebook

## Project structure
```text
Sales-Data-Analysis/
├── data/
│   └── sales_data.csv
├── outputs/
├── Sales_Data_Analysis.ipynb
├── sales_analysis.py
├── requirements.txt
└── README.md
```

## Run locally
1. Install Python 3.10 or later.
2. Open a terminal in this project folder.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run:
   ```bash
   python sales_analysis.py
   ```
5. Check the `outputs/` folder for cleaned CSV and charts.

## Run in Google Colab
1. Upload `Sales_Data_Analysis.ipynb` and the `data/sales_data.csv` file to Colab.
2. Run notebook cells from top to bottom.
3. If the CSV is uploaded separately, update the `DATA_FILE` path in the notebook's data-loading cell.

## Analysis outputs
- `outputs/cleaned_sales_data.csv`
- `outputs/monthly_sales_trend.png`
- `outputs/top_products.png`
- `outputs/city_sales.png`

## Methodology
1. Load CSV data with Pandas.
2. Convert order dates and numeric columns to appropriate data types.
3. Remove rows with missing order date or product.
4. Fill missing city with `Unknown` and numeric values with column medians.
5. Recalculate sales using quantity, unit price and discount.
6. Remove duplicate order IDs.
7. Group data by month, product and city.
8. Visualize results with Matplotlib.

## Limitations and future enhancements
- The included data is synthetic sample data; conclusions are only demonstrations.
- Add a verified business dataset for real commercial insights.
- Add profit, returns, customer segments and forecasting.
- Build an interactive dashboard using Streamlit or Power BI.
