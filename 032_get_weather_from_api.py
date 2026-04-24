
import requests

def get_weather(city, api_key):
    \"""Gets weather from OpenWeatherMap API. Requires an API key.\"""
    # Note: Requires 'requests' library
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        return {'error': str(e)}

if __name__ == "__main__":
    API_KEY = os.environ.get("OPENWEATHERMAP_API_KEY", "your_api_key_here")
    if API_KEY == "your_api_key_here":
        print("Please set an OpenWeatherMap API key to test.")
    else:
        weather_data = get_weather("London", API_KEY)
        if 'error' in weather_data:
            print(f"Error: {weather_data['error']}")
        else:
            print(f"Weather in London: {weather_data['weather'][0]['description']}, Temp: {weather_data['main']['temp']}°C")
