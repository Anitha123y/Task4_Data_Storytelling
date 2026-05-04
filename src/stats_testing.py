import pandas as pd
import scipy.stats as stats

def load_data(path):
    return pd.read_csv(path)

def t_test_discount_profit(df):
    high_discount = df[df['Discount'] > 0.2]['Profit']
    low_discount = df[df['Discount'] <= 0.2]['Profit']

    t_stat, p_value = stats.ttest_ind(high_discount, low_discount, equal_var=False)
    
    return t_stat, p_value

if __name__ == "__main__":
    df = load_data('../data/processed/cleaned_data.csv')

    t_stat, p_value = t_test_discount_profit(df)

    print("T-Statistic:", t_stat)
    print("P-Value:", p_value)

    if p_value < 0.05:
        print("Reject Null Hypothesis → Discount impacts Profit")
    else:
        print("Fail to Reject Null Hypothesis")