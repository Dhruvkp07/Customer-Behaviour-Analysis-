# Customer Behaviour Analysis

A collection of customer engagement and churn datasets for exploring behavioral, demographic, and transactional data. The repository contains raw, cleaned, and feature-enriched CSV files that can serve as starting points for customer analytics.

## Available data

| File | Description |
| --- | --- |
| [customers_raw.csv](Data/customers_raw.csv) | Raw customer data. |
| [customers_clean.csv](Data/customers_clean.csv) | A cleaned version of the customer data. |
| [customers_features.csv](Data/customers_features.csv) | A version containing additional customer features. |

The previous project notes describe a dataset of 50,000 customer records with demographic, engagement, and transaction-related fields. The data source, collection method, and license are not documented in this repository; verify them before external reuse or making population-level claims.

## Getting started

Clone the repository and inspect a CSV with Python and pandas:

```bash
pip install pandas
```

```python
import pandas as pd

customers = pd.read_csv("Data/customers_clean.csv")
print(customers.shape)
print(customers.head())
print(customers.info())
```

Run the Python code from the repository root. Compare the columns in the three files to understand how the versions differ.

## Project status

This repository currently contains the CSV files and this README. The cleaning and feature-engineering code, analysis notebooks, SQL queries, dashboards, and reports are not included, so the transformations cannot be reproduced from the repository alone.
