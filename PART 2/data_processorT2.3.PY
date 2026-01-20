def low_performing_products(transactions, threshold=10):
    """
    Identifies products with low sales

    Returns:
        list of tuples:
        (ProductName, TotalQuantity, TotalRevenue)
    """

    product_data = {}

    # Step 1: Aggregate quantity and revenue by product
    for tx in transactions:
        product = tx["ProductName"]
        quantity = tx["Quantity"]
        revenue = tx["Quantity"] * tx["UnitPrice"]

        if product not in product_data:
            product_data[product] = {
                "total_quantity": 0,
                "total_revenue": 0.0
            }

        product_data[product]["total_quantity"] += quantity
        product_data[product]["total_revenue"] += revenue

    # Step 2: Filter products with quantity < threshold
    low_performers = [
        (product,
         data["total_quantity"],
         data["total_revenue"])
        for product, data in product_data.items()
        if data["total_quantity"] < threshold
    ]

    # Step 3: Sort by total quantity (ascending)
    low_performers.sort(key=lambda x: x[1])

    return low_performers