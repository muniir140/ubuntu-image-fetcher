# project6_assignment.py
# Ubuntu-Inspired Image Fetcher
# "I am because we are"

import os
import requests
from urllib.parse import urlparse
from datetime import datetime

def fetch_image():
    url = input("https://images.unsplash.com/photo-1758797849614-aea4f74fb056?w=500&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxmZWF0dXJlZC1waG90b3MtZmVlZHw0fHx8ZW58MHx8fHx8: ").strip()

    folder = "Fetched_Images"
    os.makedirs(folder, exist_ok=True)

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        if not filename:
            filename = f"image_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"

        filepath = os.path.join(folder, filename)

        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✅ Image successfully saved as {filepath}")

    except requests.exceptions.MissingSchema:
        print("❌ Invalid URL format. Please include http:// or https://")
    except requests.exceptions.ConnectionError:
        print("❌ Failed to connect. Please check your internet connection.")
    except requests.exceptions.HTTPError as e:
        print(f"❌ HTTP Error: {e}")
    except Exception as e:
        print(f"⚠️ Something went wrong: {e}")

if __name__ == "__main__":
    fetch_image()

