import pandas as pd

df = pd.read_csv('marketing_campaign.csv', sep='\t')

# checking for missing values
print(df.isnull().sum())

# filling missing values in 'Income' column with median
df['Income'] = df['Income'].fillna(df['Income'].median())

# duplicates sum
print("Duplicate rows:", df.duplicated().sum())

# checking data types
print(df.dtypes)

# changing data type of Dt_Customer to datetime to dd-mm-yyyy format
df['Dt_Customer'] = pd.to_datetime(df['Dt_Customer'], format='%d-%m-%Y')

# standardizing column names
df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace(' ', '_')

# saving cleaned data to a new csv file
df.to_csv("marketing_campaign_cleaned.csv", index=False)

print("Cleaned dataset saved successfully!")