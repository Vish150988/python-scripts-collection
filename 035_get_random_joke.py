
import requests

def get_random_joke():
    \"""Gets a random joke from the official JokeAPI.\"""
    url = "https://v2.jokeapi.dev/joke/Any?type=single"
    try:
        response = requests.get(url)
        return response.json().get('joke', 'No joke found.')
    except requests.RequestException:
        return "Could not fetch joke."

if __name__ == "__main__":
    print(f"Random joke: {get_random_joke()}")
