import requests
BASE_URL = "https://dummyjson.com/products"
def get_all_products(limit=30):
    """
    Fetches multiple products from DummyJSON API
    """

    try:
        response = requests.get(f"{BASE_URL}?limit={limit}")
        response.raise_for_status()  # check for errors

        data = response.json()       # convert JSON to Python
        return data.get("products", [])

    except requests.RequestException as error:
        print("API Error:", error)
        return []

def get_product_by_id(product_id):
    """
    Fetches one product using its ID
    """

    try:
        response = requests.get(f"{BASE_URL}/{product_id}")
        response.raise_for_status()

        return response.json()

    except requests.RequestException as error:
        print("API Error:", error)
        return {}
    
    