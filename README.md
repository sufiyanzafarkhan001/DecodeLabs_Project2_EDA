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

## Conclusion
The analysis provides an overview of the dataset's numerical distributions, unusual values, missing data and correlations. The findings can help guide further data quality investigation and business analysis.