from scraper.fetcher import fetch_response
from bs4 import BeautifulSoup

def parse_books_from_page(page_url):
    response = fetch_response(page_url)
    if response is None:
        return [], None 
    
    soup = BeautifulSoup(response.text, 'html.parser')
    books = []
    
    for book in soup.find_all('article', class_ = 'product_pod'):
        title = book.h3.a['title']
        price_tag = book.find('p', class_ = 'price_color')
        if price_tag is not None:
            price = ''.join(c for c in price_tag.get_text() if c.isdigit() or c == '.')
        else:
            price = "N/A"
        books.append((title, price))
        
    next_button = soup.find('li',class_ = 'next')
    
    if next_button:
        next_page_url = page_url.rsplit('/', 1)[0] + '/' + next_button.a['href']
    else:
        next_page_url = None
    return books, next_page_url