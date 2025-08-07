import os
from dotenv import load_dotenv
import requests


load_dotenv()

API_KEY = os.getenv('LEONARDO_API_KEY') 
API_ACCOUNT_STATUS= os.getenv('API_ACCOUNT_STATUS_URL') 

def get_api_account_status():  
    headers = {
            "accept": "application/json",
            "authorization": f"Bearer {API_KEY}"
        }
    response = requests.get(API_ACCOUNT_STATUS, headers=headers)
    
    try:
        return response.json()
    
    except Exception as e:
        return {
                "error": "Failed to parse response",
                "text": response.text,
                "exception": str(e)
            }


def get_last_generation_info():
    import os
    from dotenv import load_dotenv
    import requests

    load_dotenv()

    API_KEY = os.getenv('LEONARDO_API_KEY')
    GENERATION_HISTORY = os.getenv('GENERATION_HISTORY_URL')

    headers = {
        "accept": "application/json",
        "authorization": f"Bearer {API_KEY}"
    }

    params = {
        "offset": 0,
        "limit": 1 
    }

    response = requests.get(GENERATION_HISTORY, headers=headers, params=params)

    try:
        data = response.json()
        latest = data.get("generations", [])[0]  

    
        return {
            "id": latest.get("id"),
            "prompt": latest.get("prompt"),
            "generated_at": latest.get("createdAt"),
            "image_url": latest.get("generated_images", [{}])[0].get("url", "N/A")
        }

    except Exception as e:
        return {
            "error": "Failed to retrieve or parse generation info",
            "text": response.text,
            "exception": str(e)
        }
