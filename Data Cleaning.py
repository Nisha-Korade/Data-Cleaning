#importing necessary libraries
import numpy as np
import pandas as pd

#loading the dataset
df=pd.read_csv('/Users/Nisha Korade/Documents/dirty_cafe_sales.csv')

print(df.head(10))
print(" ")

#checking the missing values
print('Missing Values in each column.\n')
print(df.isnull().sum())

#droping duplicates Values
df.drop_duplicates(inplace=True)

#replacing Values
df.replace('UNKNOWN',np.nan,inplace=True)
df.replace('ERROR',np.nan,inplace=True)

#Fill Missing Values 
df["Item"]=df["Item"].fillna(df["Item"].mode().iloc[0])
df["Location"]=df["Location"].fillna(df["Location"].mode().iloc[0])
df["Payment Method"]=df["Payment Method"].fillna(df["Payment Method"].mode().iloc[0])
df['Quantity'] = pd.to_numeric(df['Quantity'], errors='coerce')
df["Quantity"]=df["Quantity"].fillna(df["Quantity"].mode().iloc[0])

# Convert 'Price Per Unit' column to numeric values
df['Price Per Unit'] = pd.to_numeric(df['Price Per Unit'], errors='coerce')
df['Price Per Unit'] = df['Price Per Unit'].fillna(df.groupby('Item')['Price Per Unit'].transform('mean'))

# Convert 'Total Spent' column to numeric values
df['Total Spent'] = pd.to_numeric(df['Total Spent'], errors='coerce')
# Calculate 'Total Spent' for rows with missing values
df.loc[:, "Total Spent"] = df["Total Spent"].fillna(df["Quantity"] * df["Price Per Unit"])

df['Transaction Date'] = df['Transaction Date'].ffill()

#Showing Clean DataSet and sum of Total Null/Missing Values in it.
print("\nClean Dataset:")
print(df)
print(" ")
print("Total No. of Missing Values In Clean DataSet:")
print(df.isnull().sum())
df.to_csv('cleaned_cafe_sales_data.csv',index=False)
print(" ")
print("Data Cleaning Completed! Save Data as 'cleaned_cafe_sales_data.csv'")
