import os
import time
import requests
from dotenv import load_dotenv

load_dotenv()

ACCESS_TOKEN = os.getenv('IG_ACCESS_TOKEN')
IG_USER_ID = os.getenv('IG_USER_ID')
GRAPH_API = os.getenv('GRAPH_API', 'https://graph.facebook.com/v17.0')

def create_media_container(image_url, caption=""):
    url = f"{GRAPH_API}/{IG_USER_ID}/media"
    params = {
        'image_url': image_url,
        'caption': caption,
        'access_token': ACCESS_TOKEN
    }
    r = requests.post(url, params=params)
    r.raise_for_status()
    return r.json().get('id')

def publish_container(container_id):
    url = f"{GRAPH_API}/{IG_USER_ID}/media_publish"
    params = {
        'creation_id': container_id,
        'access_token': ACCESS_TOKEN
    }
    r = requests.post(url, params=params)
    r.raise_for_status()
    return r.json()
