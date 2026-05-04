import pandas as pd

def load_data(path):
    return pd.read_csv(path, encoding='latin1')

def clean_data(df):
    # Remove duplicates
    df = df.drop_duplicates()

    # Handle missing values
    df = df.dropna()

    # Convert date column
    df['Order Date'] = pd.to_datetime(df['Order Date'])

    return df

def save_data(df, path):
    df.to_csv(path, index=False)

if __name__ == "__main__":
    df = load_data('../data/raw/superstore.csv')
    df = clean_data(df)
    save_data(df, '../data/processed/cleaned_data.csv')