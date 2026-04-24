
import requests

def shorten_url(long_url):
    \"""Shortens a URL using the tinyurl API.\"""
    api_url = f"http://tinyurl.com/api-create.php?url={long_url}"
    try:
        response = requests.get(api_url)
        return response.text
    except requests.RequestException as e:
        return f"Error: {e}"

if __name__ == "__main__":
    print(f"Shortened URL: {shorten_url('https://www.google.com/search?q=python')}")
