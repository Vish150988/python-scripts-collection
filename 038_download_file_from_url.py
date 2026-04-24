
import requests
import os

def download_file(url, local_filename=None):
    \"""Downloads a file from a URL.\"""
    if local_filename is None:
        local_filename = url.split('/')[-1]
    try:
        with requests.get(url, stream=True) as r:
            r.raise_for_status()
            with open(local_filename, 'wb') as f:
                for chunk in r.iter_content(chunk_size=8192):
                    f.write(chunk)
        return local_filename
    except requests.RequestException as e:
        print(f"Error: {e}")
        return None

if __name__ == "__main__":
    file = download_file('https://www.google.com/images/branding/googlelogo/1x/googlelogo_color_272x92dp.png', 'google.png')
    if file:
        print(f"Downloaded {file}")
        os.remove(file)
