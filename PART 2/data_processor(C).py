def top_selling_products(transactions, n=5):
    """
    Finds top n products by total quantity sold

    Returns:
        list of tuples:
        (ProductName, TotalQuantity, TotalRevenue)
    """

    product_data = {}

    # Step 1: Aggregate quantity and revenue by ProductName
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

    # Step 2: Convert to list of tuples
    result = [
        (product,
         data["total_quantity"],
         data["total_revenue"])
        for product, data in product_data.items()
    ]

    # Step 3: Sort by total quantity sold (descending)
    result.sort(key=lambda x: x[1], reverse=True)

    # Step 4: Return top n products
    return result[:n]