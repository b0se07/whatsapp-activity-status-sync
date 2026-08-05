import requests

def fetch_json(url) : 
    response = requests.get(url)

    if response.ok :
        return response.json()

    print(f"Request Failed: {response.status_code}")
    return None

def download_image(url, filepath) :

    response = requests.get(url)

    if not response.ok:
        return False

    with open(filepath, "wb") as image :
        image.write(response.content)
    
    return True