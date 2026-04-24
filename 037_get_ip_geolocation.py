
import requests

def get_ip_location(ip_address=""):
    \"""Gets geolocation data for an IP address using the ip-api.com API.\"""
    url = f"http://ip-api.com/json/{ip_address}"
    try:
        response = requests.get(url)
        return response.json()
    except requests.RequestException:
        return {"status": "fail"}

if __name__ == "__main__":
    # Gets location for your own IP
    my_location = get_ip_location()
    print(f"Your location based on IP: {my_location.get('city', 'N/A')}, {my_location.get('country', 'N/A')}")
    # Gets location for Google's DNS
    google_dns_location = get_ip_location("8.8.8.8")
    print(f"8.8.8.8 location: {google_dns_location.get('city', 'N/A')}, {google_dns_location.get('country', 'N/A')}")
