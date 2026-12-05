# DecodeLabs Project 2 – Exploratory Data Analysis (EDA)

## Project Overview
This project focuses on Exploratory Data Analysis (EDA) of an e-commerce dataset to identify patterns, trends, distributions, outliers and relationships between numerical variables.

## Dataset Information
- Total Records: 1200
- Total Columns: 14
- Data Source: Cleaned dataset from Project 1

## Tools and Libraries
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy

## Project Structure
- `data/processed/` – Cleaned dataset
- `src/` – Python analysis scripts
- `reports/` – Statistical reports and findings
- `visualizations/` – EDA graphs and heatmaps
- `notebooks/` – Notebook workspace

## Analysis Performed
1. Dataset Overview
2. Descriptive Statistics
3. Distribution Analysis
4. Outlier Detection using IQR
5. Pearson and Spearman Correlation Analysis
6. Key Findings
7. Detailed ItemsInCart Investigation

## Key Findings
- Dataset contains 1200 records and 14 columns.
- No exact duplicate records were found.
- Date column contains 1200 missing values.
- ItemsInCart contains 124 IQR-detected outliers.
- Quantity and UnitPrice both show positive relationships with TotalPrice.
- ItemsInCart contains unusually large values requiring further investigation.
- ItemsInCart contains 124 values above the IQR upper limit of 14.
- Its maximum value is 99,102, compared with a median of 6.
- These unusual values may indicate a data quality or column mapping issue.
- No outliers were removed; the original cleaned dataset was preserved.

## Output Files
- Descriptive statistics
- Correlation matrices
- EDA summary
- Data quality notes
- Distribution plots
- Correlation heatmap

## Executive Summary

### 1. Problem Statement
The objective of this project is to analyze an e-commerce dataset and identify patterns, trends, missing values, outliers and relationships between numerical variables.

### 2. Methodology
The analysis was performed using Python libraries such as Pandas, NumPy, Matplotlib, Seaborn and SciPy. The process included dataset overview, descriptive statistics, distribution analysis, IQR-based outlier detection and Pearson and Spearman correlation analysis.

### 3. Key Findings
- The dataset contains 1,200 records and 14 columns.
- No exact duplicate records were found.
- The Date column contains 1,200 missing values.
- ItemsInCart has 124 values above the IQR upper limit of 14.
- The maximum ItemsInCart value is 99,102, while its median is 6.
- Quantity and UnitPrice show positive relationships with TotalPrice.
- No outliers were removed during the analysis.

### 4. Business Impact
The analysis highlights potential data quality issues that may affect reporting and business decisions. Identifying unusual values and missing information can help improve data reliability and support better analysis of customer orders and sales.

### 5. Recommendations
- Verify unusually large ItemsInCart values against the original source data.
- Investigate the missing Date values.
- Review the two incomplete records.
- Preserve original data until suspicious values are verified.
- Perform further analysis after resolving data quality issues.

## Conclusion
This project demonstrates the use of Exploratory Data Analysis to understand an e-commerce dataset. It identifies important statistical patterns, missing values, unusual observations and relationships between numerical variables. The findings provide a foundation for further data cleaning and business analysis.
## How to Run

### 1. Install Required Libraries

```bash
pip install pandas numpy matplotlib seaborn scipy openpyxl
```

### 2. Run the Analysis Scripts

Open the terminal in the project root directory and execute the scripts one by one:

```bash
python src/01_data_overview.py
python src/02_descriptive_statistics.py
python src/03_distribution_analysis.py
python src/04_outlier_detection.py
python src/05_correlation_analysis.py
python src/06_key_findings.py
python src/07_items_in_cart_investigation.py
```

### 3. Dataset Location

The cleaned dataset is available at:

`data/processed/cleaned_dataset.csv`

### 4. Output Location

Reports are saved in the `reports/` folder and visualizations are saved in the `visualizations/` folder.