
import requests

def convert_currency(amount, from_currency, to_currency):
    \"""Converts currency using the ExchangeRate-API (free tier available).\"""
    # Note: API may change. This is for demonstration.
    url = f"https://api.exchangerate-api.com/v4/latest/{from_currency}"
    try:
        response = requests.get(url).json()
        rate = response['rates'][to_currency]
        return amount * rate
    except Exception as e:
        return f"Error: {e}"

if __name__ == "__main__":
    # Example: Convert 100 USD to EUR
    converted_amount = convert_currency(100, "USD", "EUR")
    print(f"100 USD is approximately {converted_amount:.2f} EUR")
