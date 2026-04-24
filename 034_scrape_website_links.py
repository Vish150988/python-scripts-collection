
import requests
from bs4 import BeautifulSoup

def scrape_links(url):
    \"""Scrapes all links from a webpage. Requires 'beautifulsoup4' and 'lxml'.\"""
    try:
        response = requests.get(url)
        soup = BeautifulSoup(response.text, 'lxml')
        return [a['href'] for a in soup.find_all('a', href=True)]
    except requests.RequestException as e:
        return [f"Error: {e}"]

if __name__ == "__main__":
    links = scrape_links('https://www.example.com')
    print(f"Links found on example.com: {links}")
