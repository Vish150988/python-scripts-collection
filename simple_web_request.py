
import requests

def fetch_url_content(url):
    \"""Fetches content from a given URL using requests library.\"""
    try:
        response = requests.get(url)
        response.raise_for_status() # Raise an HTTPError for bad responses (4xx or 5xx)
        print(f"Successfully fetched content from {url}")
        return response.text
    except requests.exceptions.RequestException as e:
        print(f"Error fetching URL {url}: {e}")
        return None

if __name__ == "__main__":
    # This requires the 'requests' library to be installed: pip install requests
    url_to_fetch = "https://www.example.com"
    content = fetch_url_content(url_to_fetch)
    if content:
        print("First 200 characters of content:\n", content[:200])
