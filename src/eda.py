import pandas as pd

def load_data(path):
    return pd.read_csv(path)

def sales_by_category(df):
    return df.groupby('Category')['Sales'].sum()

def profit_by_region(df):
    return df.groupby('Region')['Profit'].sum()

def discount_vs_profit(df):
    return df[['Discount', 'Profit']]

if __name__ == "__main__":
    df = load_data('../data/processed/cleaned_data.csv')

    print("Sales by Category:\n", sales_by_category(df))
    print("\nProfit by Region:\n", profit_by_region(df))