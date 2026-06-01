# Task 1 - Data Cleaning and Preprocessing

## Objective

The objective of this task was to clean and prepare a raw dataset by identifying and handling missing values, checking for duplicate records, standardizing formats, and ensuring data consistency for further analysis.

## Tools Used

* Python
* Pandas

## Dataset

Marketing Campaign Dataset (Kaggle)

## Cleaning Process

### 1. Missing Values

* Checked the dataset for missing values using Pandas.
* Found 24 missing values in the `Income` column.
* Replaced missing values using the median income value.

### 2. Duplicate Records

* Checked the dataset for duplicate rows.
* No duplicate records were found.

### 3. Data Type Standardization

* Converted the `Dt_Customer` column from `object` type to `datetime` format for consistency.

### 4. Column Name Standardization

* Converted all column names to lowercase.
* Replaced spaces with underscores to maintain a clean and uniform naming convention.

## Output

The cleaned dataset was saved as:

`marketing_campaign_cleaned.csv`

## Repository Contents

* `marketing_campaign.csv` - Original dataset
* `marketing_campaign_cleaned.csv` - Cleaned dataset
* `data-clean.py` - Python script used for cleaning and preprocessing
* `summary.txt` - Short summary of changes made
* `README.md` - Project documentation