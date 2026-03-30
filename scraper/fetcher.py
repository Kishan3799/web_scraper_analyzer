import requests
import time

def fetch_response(page_url):
    try:
        response = requests.get(page_url)
        response.raise_for_status()
        time.sleep(1)
        return response
    except requests.exceptions.RequestException as error:
        if error.response is not None:
           print(f"Error fetching URL: {error} (Status code: {error.response.status_code})")
        else:
              print(f"Error fetching URL: {error}")
        return None
    
