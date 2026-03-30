page_url = input("Enter Site URL for scraping: ")
all_books = []

print("\nScraping all pages...")
while page_url:
    books, page_url = parse_books_from_page(page_url=page_url)
    all_books.extend(books)

export_to_csv(all_books=all_books)
print(f"Total books scraped: {len(all_books)}")