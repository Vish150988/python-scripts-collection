
import requests
import os

def download_file(url, local_filename=None):
    \"""Downloads a file from a URL to the current directory.
    If local_filename is None, uses the filename from the URL.
    \"""
    if local_filename is None:
        local_filename = url.split('/')[-1] # Extract filename from URL

    try:
        with requests.get(url, stream=True) as r:
            r.raise_for_status()
            with open(local_filename, 'wb') as f:
                for chunk in r.iter_content(chunk_size=8192):
                    f.write(chunk)
        print(f"Successfully downloaded {url} to {local_filename}")
        return local_filename
    except requests.exceptions.RequestException as e:
        print(f"Error downloading {url}: {e}")
        return None

if __name__ == "__main__":
    # This requires the 'requests' library to be installed: pip install requests
    # Example: Download a small image (replace with a safe URL if needed)
    test_url = "https://www.google.com/images/branding/googlelogo/1x/googlelogo_color_272x92dp.png"
    downloaded_file = download_file(test_url, "google_logo.png")
    
    if downloaded_file and os.path.exists(downloaded_file):
        print(f"Downloaded file: {downloaded_file}, size: {os.path.getsize(downloaded_file)} bytes")
        # Clean up
        os.remove(downloaded_file)
