
import requests

def check_website_status(url):
    \"""Checks if a website is online and returns the status code.\"""
    try:
        response = requests.get(url, timeout=5)
        return response.status_code
    except requests.ConnectionError:
        return 'Offline'

if __name__ == "__main__":
    print(f"Status of https://www.google.com: {check_website_status('https://www.google.com')}")
