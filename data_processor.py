import pandas as pd
import numpy as np

def clean_data(input_file, output_file):
    """
    Reads data from a CSV file, performs data cleaning, and saves the cleaned data to a new CSV file.

    Args:
        input_file (str): The path to the input CSV file.
        output_file (str): The path to save the cleaned CSV file.
    """
    # Read the dataset
    print(f"Reading data from {input_file}...")
    df = pd.read_csv(input_file, encoding='latin1')
    print("Initial data shape:", df.shape)
    print("Initial missing values:")
    print(df.isnull().sum())

    # --- Data Cleaning Steps ---

    # 1. Remove special stock codes
    special_codes = ['POST', 'M', 'C2', 'BANK CHARGES', 'PADS', 'DOT', 'AMAZONFEE']
    df = df[~df['StockCode'].astype(str).isin(special_codes)]
    print(f"\nData shape after removing special stock codes: {df.shape}")

    # 2. Remove cancelled invoices (InvoiceNo starts with 'C')
    df = df[~df['InvoiceNo'].astype(str).str.startswith('C')]
    print(f"Data shape after removing cancelled invoices: {df.shape}")

    # 3. Drop rows with missing CustomerID
    df.dropna(axis=0, subset=['CustomerID'], inplace=True)
    print("\nData shape after dropping rows with missing CustomerID:", df.shape)

    # 4. Convert CustomerID to integer
    df['CustomerID'] = df['CustomerID'].astype(int)

    # 5. Handle missing Description
    df['Description'].fillna('No description available', inplace=True)

    # 6. Remove rows with non-positive Quantity and UnitPrice
    df = df[(df['Quantity'] > 0) & (df['UnitPrice'] > 0)]
    print("Data shape after removing non-positive Quantity and UnitPrice:", df.shape)

    # 7. Remove outliers from Quantity and UnitPrice using the IQR method
    for col in ['Quantity', 'UnitPrice']:
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        
        initial_shape = df.shape
        df = df[(df[col] >= lower_bound) & (df[col] <= upper_bound)]
        print(f"Data shape after removing outliers from {col}: {df.shape} (removed {initial_shape[0] - df.shape[0]} rows)")

    # 8. Convert InvoiceDate to datetime objects
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

    # 9. Remove duplicate rows
    df.drop_duplicates(inplace=True)
    print("Data shape after dropping duplicates:", df.shape)

    # --- End of Cleaning ---

    # Display info of the cleaned dataframe
    print("\nCleaned data info:")
    df.info()
    print("\nCleaned data missing values:")
    print(df.isnull().sum())
    print("\nCleaned data shape:", df.shape)

    # Save the cleaned dataframe to a new CSV file
    print(f"\nSaving cleaned data to {output_file}...")
    df.to_csv(output_file, index=False)
    print("Data cleaning complete.")

if __name__ == '__main__':
    # Define the input and output file paths
    input_csv = 'online_retail.csv'
    output_csv = 'online_retail_cleaned.csv'
    
    # Run the data cleaning process
    clean_data(input_csv, output_csv)
