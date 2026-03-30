import pandas as pd

def load_books(filepath):
    try:
        df = pd.read_csv(filepath)
        df['Price'] = pd.to_numeric(df['Price'], errors='coerce')
        return df
    except FileNotFoundError as e:
        print(e)
        return None
    
def get_statistics(df):
    if df is None:
        return None
    
    min_price_idx = df['Price'].idxmin()
    max_price_idx = df['Price'].idxmax()
    
    return {
        "average_price": df['Price'].mean(),
        "min_price": df['Price'].min(),
        "max_price": df['Price'].max(),
        "total_books": len(df),
        "cheapest_book": df.loc[min_price_idx]['Title'],
        "most_expensive_book": df.loc[max_price_idx]['Title'],
        "what_gives": df.nlargest(10, 'Price')
    }
    