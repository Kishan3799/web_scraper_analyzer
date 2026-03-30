from scraper.parser import parse_books_from_page
from output.exporter import export_to_csv
from analysis.analyzer import get_statistics, load_books
from analysis.vizualizer import plot_price_distribution, plot_top_expensive
from config import FILE_PATH
import os
# page_url = input("Enter Site URL for scraping: ")
# all_books = []

# print("\nScraping all pages...")
# while page_url:
#     books, page_url = parse_books_from_page(page_url=page_url)
#     all_books.extend(books)

# export_to_csv(all_books=all_books)
# print(f"Total books scraped: {len(all_books)}")

df = load_books(os.path.join(FILE_PATH, "books.csv"))
stats = get_statistics(df)
print(f"Total Books:       {stats['total_books']}")
print(f"Average Price:     £{stats['average_price']:.2f}")
print(f"Min Price:         £{stats['min_price']:.2f}")
print(f"Max Price:         £{stats['max_price']:.2f}")
print(f"Cheapest Book:     {stats['cheapest_book']}")
print(f"Most Expensive:    {stats['most_expensive_book']}")
print(f"Answer is          {stats["what_gives"]}")

plot_price_distribution(df)
plot_top_expensive(df)