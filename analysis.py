import pandas as pd

def load_data():
    df = pd.read_csv('data/retail_data.csv')
    return df

def basic_info(df):
    print("First 5 rows:")
    print(df.head())
    print("\nData Info:")
    print(df.info())
    print("\nSummary Stats:")
    print(df.describe())

def top_products(df):
    print("\nTop Products by Sales:")
    top = df.groupby('Product')['Sales'].sum().sort_values(ascending=False)
    print(top.head())
    return top

def category_analysis(df):
    print("\nSales by Category:")
    category = df.groupby('Category')['Sales'].sum()
    print(category)
    return category

def main():
    df = load_data()
    basic_info(df)
    top_products(df)
    category_analysis(df)

if __name__ == "__main__":
    main()
