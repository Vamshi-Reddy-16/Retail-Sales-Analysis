# Retail Sales Analysis

> Explore customer behavior, product categories and sales trends through data analysis.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas) ![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=flat-square&logo=jupyter&logoColor=white)

## Overview

Explore customer behavior, product categories and sales trends through data analysis. This learning-oriented project uses a Jupyter notebook to document the workflow and its outputs.

## Workflow

1. Load and inspect the dataset.
2. Generate statistical summaries and check missing values.
3. Explore customer and product-category patterns.
4. Visualize sales and examine correlations.

## Repository contents

| File | Purpose |
| --- | --- |
| [`Retail_Sales_Analysis.ipynb`](./Retail_Sales_Analysis.ipynb) | Notebook containing code and analysis |
| [`retail_sales_dataset.csv`](./retail_sales_dataset.csv) | Input dataset |

## Technology stack

Python, Pandas, NumPy, Matplotlib, Seaborn, Jupyter.

## Getting started

```bash
git clone https://github.com/Vamshi-Reddy-16/Retail-Sales-Analysis.git
cd Retail-Sales-Analysis
python -m pip install jupyter pandas numpy matplotlib seaborn
python -m jupyter notebook Retail_Sales_Analysis.ipynb
```

Run the notebook cells in order from the repository directory. Refer to the notebook for exact preprocessing choices and results.

## Author

[Kotha Vamshidhar Reddy](https://github.com/Vamshi-Reddy-16) · CSE (AI & ML)

## Standalone transaction analytics

Run `python sales_report.py retail_sales_dataset.csv` to validate transaction IDs, quantities and exact line totals and emit monthly and category summaries. Revenue is serialized as a decimal string to preserve precision. `customer_summary.customer_rfm` calculates recency, transaction frequency and spend using an explicit observation cutoff.

Run `python -m unittest test_sales_extensions -v`; original notebook remains unchanged.

The JSON sales report (`python sales_report.py retail_sales_dataset.csv`) includes month-over-month growth as a fraction; a missing or zero prior month yields null, and monetary values are exact decimal strings. Run `python customer_report.py retail_sales_dataset.csv --as-of 2023-12-31` for customer RFM at an explicit inclusive cutoff, excluding future transactions.
