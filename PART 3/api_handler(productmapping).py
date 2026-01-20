from api_handler import fetch_all_products


def create_product_mapping(api_products):
    """
    Creates a mapping of product IDs to product info

    Parameters:
        api_products: list of product dictionaries from fetch_all_products()

    Returns:
        dict mapping product ID to product details
    """

    product_mapping = {}

    for product in api_products:
        product_id = product.get("id")

        if product_id is None:
            continue  # skip invalid product

        product_mapping[product_id] = {
            "title": product.get("title"),
            "category": product.get("category"),
            "brand": product.get("brand"),
            "rating": product.get("rating")
        }

    return product_mapping


api_products = fetch_all_products()
product_map = create_product_mapping(api_products)

print("Total products in mapping:", len(product_map))

# Test one product
print("Product ID 1 details:")
print(product_map[1])