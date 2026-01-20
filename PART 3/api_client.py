from api_products import get_all_products, get_product_by_id

# Test getting multiple products
products = get_all_products(limit=5)
print("Products fetched:", len(products))
print("First product:", products[0])

# Test getting one product
product = get_product_by_id(1)
print("Single product:", product.get("title"), "-", product.get("price"))

products = ["products"]

import requests

response = requests.get('https://dummyjson.com/products/search?q=phone')

print("Status code:", response.status_code)

data = response.json()

products = data["products"]

print("Total phones found:", len(products))
print("First product:", products[0]["title"])
product = {
  "id": 1,
  "title": "iPhone 9",
  "price": 549,
  "stock": 94
}

total_value = product["price"] * product["stock"]
print("Total inventory value:", total_value)