import requests
import logging

logger = logging.getLogger(__name__)

class DogProvider:
    def __init__(self):
        self.base_url = "https://dog.ceo/api"
    
    def get_random_dog(self):
        try:
            response = requests.get(f"{self.base_url}/breeds/image/random", timeout=10)
            response.raise_for_status()
            data = response.json()
            
            if data.get('status') != 'success':
                raise Exception('API error')
            
            image_url = data['message']
            breed = image_url.split('/')[4] if 'breeds' in image_url else 'unknown'
            
            return {
                'image_url': image_url,
                'breed': breed,
                'success': True
            }
        except Exception as e:
            logger.error(f"Dog API error: {e}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def get_dog_by_breed(self, breed: str):
        try:
            response = requests.get(
                f"{self.base_url}/breed/{breed}/images/random",
                timeout=10
            )
            
            if response.status_code == 404:
                return {
                    'success': False,
                    'error': 'Breed not found'
                }
            
            response.raise_for_status()
            data = response.json()
            
            if data.get('status') != 'success':
                raise Exception('API error')
            
            return {
                'image_url': data['message'],
                'breed': breed,
                'success': True
            }
        except Exception as e:
            logger.error(f"Dog API search error: {e}")
            return {
                'success': False,
                'error': str(e)
            }
