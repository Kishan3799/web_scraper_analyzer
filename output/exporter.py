import csv
import os
from config import FILE_PATH

def export_to_csv(all_books):
    os.makedirs(FILE_PATH, exist_ok=True)
    try:
        with open(os.path.join(FILE_PATH, "books.csv"), 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(["Title", "Price"])
            writer.writerows(all_books)
        print(f"Saved {len(all_books)} books to {FILE_PATH}books.csv")
    except IOError as e:
        print(e)