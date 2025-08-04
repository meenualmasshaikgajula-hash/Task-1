# Task-1
#  Data Cleaning - Task 1 (Mall Customer Segmentation)

##  Dataset Used:
**Mall_Customers.csv** (Kaggle Mall Customer Segmentation Data)

##  Objective:
To clean and preprocess the raw customer data for further analysis by addressing:
- Missing values
- Duplicates
- Inconsistent formats
- Improper column names
- Data type mismatches

##  Tools:
- Python
- Pandas

##  Cleaning Steps Performed:

1. **Loaded** the raw CSV file using `pandas.read_csv`.
2. **Displayed** initial shape, column names, and missing value count.
3. **Renamed** column headers to lowercase and replaced spaces with underscores.
4. **Removed** duplicate rows using `drop_duplicates`.
5. **Handled missing values** using forward fill (`fillna(method='ffill')`).
6. **Converted data types** (e.g., age converted to numeric).
7. **Standardized text values** (e.g., gender column converted to lowercase).
8. **Exported** the cleaned dataset as `mall_customers_cleaned.csv`.

##  Output:
- Cleaned dataset file: `mall_customers_cleaned.csv`

##  Submission:
This script and cleaned dataset are part of the Data Analyst Internship Task 1.
