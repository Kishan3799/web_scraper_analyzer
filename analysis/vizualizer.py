import matplotlib.pyplot as plt
import numpy as np

def plot_price_distribution(df):
    plt.figure(figsize=(10, 6))
    plt.hist(df['Price'], bins=10)
    plt.xlabel("Price (£)")
    plt.ylabel("Frequency")
    plt.title("Price Distribution of All Books")
    plt.tight_layout()
    plt.savefig("data/results/price_distribution.png")
    plt.close()
    print("✅ Saved price_distribution.png")
    
def plot_top_expensive(df):
    plt.figure(figsize=(10, 6))
    top10 = df.nlargest(10, 'Price')
    plt.bar(top10['Title'], top10['Price'])
    plt.xticks(rotation = 45, ha='right')
    plt.xlabel("Book Title")
    plt.ylabel("Price (£)")
    plt.title("Price Distribution of top expensive books")
    plt.tight_layout()
    plt.savefig("data/results/top_expensive.png")
    plt.close()
    print("✅ Saved top_expensive.png")
    
