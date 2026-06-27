import requests
import os
import logging

def post_to_facebook(message):
    """
    Posts a message to Facebook Page using Graph API.
    """
    page_id = os.environ.get('FB_PAGE_ID')
    access_token = os.environ.get('FB_ACCESS_TOKEN')
    
    if not page_id or not access_token:
        logging.info("FB_PAGE_ID or FB_ACCESS_TOKEN not found. Mocking Facebook post.")
        logging.info(f"--- MOCK FB POST ---\n{message}\n--------------------")
        return True

    try:
        url = f"https://graph.facebook.com/v19.0/{page_id}/feed"
        payload = {
            'message': message,
            'access_token': access_token
        }
        
        response = requests.post(url, data=payload)
        response.raise_for_status() # Raise exception for bad status codes
        
        logging.info(f"Successfully posted to Facebook: {response.json().get('id')}")
        return True
    except Exception as e:
        logging.error(f"Error posting to Facebook: {e}")
        if hasattr(e, 'response') and e.response is not None:
             logging.error(f"FB API Response: {e.response.text}")
        return False
