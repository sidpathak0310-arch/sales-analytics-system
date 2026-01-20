import requests
BASE_URL = "https://dummyjson.com/products"
def fetch_all_products():
    """
    Fetches all products from DummyJSON API

    Returns:
        list of product dictionaries
    """

    try:
        # Call API with limit=100
        response = requests.get(f"{BASE_URL}?limit=100")
        response.raise_for_status()  # raises error if API fails

        data = response.json()
        products = data.get("products", [])

        print("API fetch successful. Products fetched:", len(products))
        return products

    except requests.RequestException as error:
        print("API fetch failed:", error)
        return []
    from utils.api_handler import fetch_all_products

products = fetch_all_products()
from api_handler import fetch_all_products

products = fetch_all_products()

print(type(products))
if products:
    print(products[0])
    

    import os

def enrich_sales_data(transactions, product_mapping):
    """
    Enriches transaction data with API product information
    """

    enriched_transactions = []

    # Ensure output directory exists
    os.makedirs("data", exist_ok=True)
    output_file = "data/enriched_sales_data.txt"

    for tx in transactions:
        enriched_tx = tx.copy()

        # Default API fields
        enriched_tx["API_Category"] = None
        enriched_tx["API_Brand"] = None
        enriched_tx["API_Rating"] = None
        enriched_tx["API_Match"] = False

        try:
            # Extract numeric ID from ProductID (P101 -> 101)
            product_id_str = tx.get("ProductID", "")
            numeric_id = int(product_id_str.replace("P", ""))

            # Check if product exists in API mapping
            if numeric_id in product_mapping:
                api_product = product_mapping[numeric_id]

                enriched_tx["API_Category"] = api_product.get("category")
                enriched_tx["API_Brand"] = api_product.get("brand")
                enriched_tx["API_Rating"] = api_product.get("rating")
                enriched_tx["API_Match"] = True

        except Exception:
            # Any error → keep API_Match False
            pass

        enriched_transactions.append(enriched_tx)

    # Write enriched data to file
    if enriched_transactions:
        headers = list(enriched_transactions[0].keys())

        with open(output_file, "w", encoding="utf-8") as f:
            # Write header
            f.write("|".join(headers) + "\n")

            # Write rows
            for tx in enriched_transactions:
                row = [str(tx.get(h, "")) for h in headers]
                f.write("|".join(row) + "\n")

    print(f"Enriched data saved to {output_file}")
    return enriched_transactions

from file_handler import read_sales_data
from parser import parse_transactions
from validator import validate_and_filter
from api_handler import fetch_all_products, create_product_mapping, enrich_sales_data

# Load sales data
raw = read_sales_data("sales_data.txt")
parsed = parse_transactions(raw)
valid_transactions, _, _ = validate_and_filter(parsed)

# Load API data
api_products = fetch_all_products()
product_mapping = create_product_mapping(api_products)

# Enrich sales data
enriched = enrich_sales_data(valid_transactions, product_mapping)

# Check one record
print(enriched[0])



import os

def save_enriched_data(enriched_transactions, filename='data/enriched_sales_data.txt'):
    """
    Saves enriched transactions back to file
    """

    # If there is no data, do nothing
    if not enriched_transactions:
        print("No enriched data to save.")
        return

    # Ensure output directory exists
    os.makedirs(os.path.dirname(filename), exist_ok=True)

    # Define header order explicitly (important)
    headers = [
        "TransactionID",
        "Date",
        "ProductID",
        "ProductName",
        "Quantity",
        "UnitPrice",
        "CustomerID",
        "Region",
        "API_Category",
        "API_Brand",
        "API_Rating",
        "API_Match"
    ]

    with open(filename, "w", encoding="utf-8") as file:
        # Write header
        file.write("|".join(headers) + "\n")

        # Write each transaction
        for tx in enriched_transactions:
            row = []
            for field in headers:
                value = tx.get(field)

                # Handle None values
                if value is None:
                    value = ""

                row.append(str(value))

            file.write("|".join(row) + "\n")

    print(f"Enriched data successfully saved to {filename}")